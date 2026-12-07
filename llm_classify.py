"""Classify a client query into religion/politics tiers with a local Ollama LLM.

The LLM receives the client's description and must answer with JSON that
matches a strict schema (Ollama 'structured outputs'), restricted to the 12
tier names used by the corpus. Temperature is pinned to 0, and every response
is cached on disk keyed by (model, query) so evaluation reruns are
deterministic and make no further LLM calls.

A classification failure returns None; callers block the search with a clear
error (there is no fallback ranking).

Setup:
    ollama serve
    ollama pull llama3.1:8b

Uses only the Python standard library (urllib).
See search_core.py for the corpus grid and category descriptions.
"""

from __future__ import annotations

import hashlib
import json
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from search_core import (
    POLITICS_DESCRIPTIONS,
    POLITICS_TIERS,
    RELIGION_DESCRIPTIONS,
    RELIGION_TIERS,
)

LLM_MODEL_NAME = "llama3.1:8b"
OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
REQUEST_TIMEOUT_SECONDS = 120
MAX_ATTEMPTS = 3

# Disk cache: query classification -> tier pair. Keeps evaluate.py reruns
# deterministic and avoids re-paying latency for seen queries.
CACHE_PATH = Path(__file__).with_name(".llm_classification_cache.json")

# Ollama structured output: a JSON schema the model must satisfy exactly.
_RESPONSE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "religion_tier": {"type": "string", "enum": list(RELIGION_TIERS)},
        "politics_tier": {"type": "string", "enum": list(POLITICS_TIERS)},
    },
    "required": ["religion_tier", "politics_tier"],
    "additionalProperties": False,
}


def _tier_lines(descriptions: dict[str, str]) -> str:
    return "\n".join(f"- {tier}: {text}" for tier, text in descriptions.items())


_SYSTEM_PROMPT = (
    "You classify a prospective therapy client's self-description into exactly "
    "one religion tier and exactly one politics tier for a therapist-matching "
    "directory. The client is seeking help for depression or anxiety; every "
    "therapist is equally qualified, so only the worldview matters.\n\n"
    "Religion tiers (Christianity only, any denomination):\n"
    f"{_tier_lines(RELIGION_DESCRIPTIONS)}\n\n"
    "Politics tiers:\n"
    f"{_tier_lines(POLITICS_DESCRIPTIONS)}\n\n"
    "Guidance:\n"
    "- Negation is meaningful. 'No religion, no politics' or 'strictly "
    "nonpolitical' is the client's own stance, not indifference: choose the "
    "matching tier (religion axis: neutral or secular_strong; politics axis: "
    "pol_nonpolitical).\n"
    "- 'Raised in church but not churchgoing / cultural Christian' means "
    "faith_nominal. 'Belief rarely comes up / clinical focus only' means "
    "faint.\n"
    "- 'Explicitly secular / atheist / no prayer ever' means secular_strong; "
    "'religion isn't pushed either way / no religious agenda' means neutral.\n"
    "- 'Deconstructing, post-church, between denominations, still sorting out "
    "faith' means ambiguous.\n"
    "- For politics, judge intensity: explicit MAGA/America-first is "
    "pol_far_conservative; stated Republican values are pol_conservative; "
    "'lean right but keep politics out of sessions' is "
    "pol_moderate_conservative; open progressive/anti-Trump is "
    "pol_far_liberal; a gentle lean is pol_moderate_liberal.\n"
    "- Consider BOTH axes independently; a devout Christian can be far-left "
    "and an atheist can be far-right.\n"
    "Respond with only the JSON object matching the schema."
)


def _cache_load() -> dict[str, dict[str, str]]:
    if CACHE_PATH.is_file():
        try:
            return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return {}
    return {}


def _cache_store(cache: dict[str, dict[str, str]]) -> None:
    CACHE_PATH.write_text(
        json.dumps(cache, indent=2, sort_keys=True), encoding="utf-8"
    )


def classify_query(query: str) -> dict[str, str] | None:
    """Return {'religion_tier': ..., 'politics_tier': ...} or None on failure.

    Cached results are returned without contacting Ollama. A failed or
    invalid response triggers up to MAX_ATTEMPTS retries, then None so
    callers can block the search with a clear error.
    """
    query = query.strip()
    cache = _cache_load()
    key = hashlib.sha256(f"{LLM_MODEL_NAME}\x00{query}".encode("utf-8")).hexdigest()
    if key in cache:
        return cache[key]

    payload = {
        "model": LLM_MODEL_NAME,
        "messages": [
            {"role": "system", "content": _SYSTEM_PROMPT},
            {"role": "user", "content": query},
        ],
        "stream": False,
        "format": _RESPONSE_SCHEMA,
        "options": {"temperature": 0, "num_predict": 64},
    }
    request = urllib.request.Request(
        OLLAMA_CHAT_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            with urllib.request.urlopen(
                request, timeout=REQUEST_TIMEOUT_SECONDS
            ) as response:
                result = json.loads(response.read().decode("utf-8"))
            parsed = json.loads(result["message"]["content"])
            religion = parsed.get("religion_tier")
            politics = parsed.get("politics_tier")
            if religion in RELIGION_TIERS and politics in POLITICS_TIERS:
                entry = {"religion_tier": religion, "politics_tier": politics}
                cache[key] = entry
                _cache_store(cache)
                return entry
            # Schema violation despite 'format': retry.
            raise ValueError(parsed)
        except (urllib.error.URLError, TimeoutError, KeyError, ValueError, json.JSONDecodeError):
            if attempt == MAX_ATTEMPTS:
                # Caller blocks the search; there is no fallback ranking.
                return None
            time.sleep(2 * attempt)
    return None


def classify_queries(
    queries: list[dict[str, Any]],
    progress_prefix: str = "",
) -> dict[str, dict[str, str] | None]:
    """Classify a batch, keyed by query id. Missing Ollama -> None values."""
    results: dict[str, dict[str, str] | None] = {}
    for position, query_record in enumerate(queries, start=1):
        results[query_record["id"]] = classify_query(query_record["query"])
        print(
            f"{progress_prefix}{position}/{len(queries)} classified",
            end="\r",
        )
    print()
    return results

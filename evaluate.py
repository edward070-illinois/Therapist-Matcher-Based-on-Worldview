# Evaluates the app's LLM tier classification (via Ollama) and writes
# results.txt. Besides the overall metrics, the report gives results for each
# of the 36 (religion x politics) categories individually (3 queries per
# category) and audits every LLM misclassification by name. LLM answers are
# cached on disk (.llm_classification_cache.json), so reruns are deterministic
# and cost nothing once every query is classified.
from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

from data.profiles import PROFILES
from data.queries import QUERIES
from llm_classify import LLM_MODEL_NAME, classify_queries
from search_core import (
    POLITICS_TIERS,
    RELIGION_TIERS,
    profile_categories,
)

# Evaluated system: the app's LLM tier classification. The former Pyserini
# BM25 baseline and the MRR@10 diagnostic have been removed.
LLM_SYSTEM_NAME = f"Ollama LLM tier classification ({LLM_MODEL_NAME})"

# Primary evaluation metric: Precision@5. The app displays exactly five
# profiles per search, so P@5 measures the quality of the visible result list.
PRIMARY_METRIC = "Precision@5"
# Additional cutoffs for the precision/recall curve.
PRECISION_RECALL_CUTOFFS = (3, 5, 10)

# Cell structure of the query set: 3 queries per (religion x politics) cell,
# numbered sequentially, so a query's target cell derives from its ID.
QUERIES_PER_CELL = 3

# The 36 (religion x politics) categories in grid order, religion-major.
ALL_CELLS = [
    (religion, politics)
    for religion in RELIGION_TIERS
    for politics in POLITICS_TIERS
]


def _query_cell(query: dict[str, Any]) -> tuple[str, str]:
    """Return (religion_tier, politics_tier) of the cell a query targets.

    Queries are numbered q001-q108, three per cell, religion-major with
    politics varying fastest — mirroring the profile grid in profiles.py.
    """
    query_number = int(query["id"][1:])
    cell = (query_number - 1) // QUERIES_PER_CELL
    religion = RELIGION_TIERS[cell // len(POLITICS_TIERS)]
    politics = POLITICS_TIERS[cell % len(POLITICS_TIERS)]
    return religion, politics


def _cell_name(cell: tuple[str, str]) -> str:
    """Human-readable category label, e.g. 'faith_strong x far_conservative'."""
    religion, politics = cell
    return f"{religion} x {politics.removeprefix('pol_')}"


def _rank_llm(
    classifications: dict[str, dict[str, str] | None],
) -> dict[str, list[str]]:
    """Rank with the app's LLM classification: the predicted cell's profiles
    first in stable-ID order, then all remaining profiles in stable-ID order.

    A failed classification mirrors the app's blocked search: the query gets
    an empty ranking and therefore scores zero on every retrieval metric.
    """
    rankings: dict[str, list[str]] = {}
    for query in QUERIES:
        prediction = classifications[query["id"]]
        if prediction is None:
            rankings[query["id"]] = []
            continue
        target = (prediction["religion_tier"], prediction["politics_tier"])
        in_cell = [
            profile["id"]
            for profile in PROFILES
            if profile_categories(profile) == target
        ]
        out_cell = [
            profile["id"]
            for profile in PROFILES
            if profile_categories(profile) != target
        ]
        rankings[query["id"]] = in_cell + out_cell
    return rankings


def _precision_at(ranking: list[str], relevant_ids: set[str], cutoff: int) -> float:
    """Fraction of the first `cutoff` results that are judged relevant."""
    return sum(profile_id in relevant_ids for profile_id in ranking[:cutoff]) / cutoff


def _average_precision_at_10(ranking: list[str], relevant_ids: set[str]) -> float:
    """Average precision at cutoff 10, normalized by the relevant count."""
    hits = 0
    precision_sum = 0.0
    for rank, profile_id in enumerate(ranking[:10], start=1):
        if profile_id in relevant_ids:
            hits += 1
            precision_sum += hits / rank
    # Normalize by the total expected count so unrecalled items still penalize AP.
    return precision_sum / len(relevant_ids) if relevant_ids else 0.0


def _recall_at(ranking: list[str], relevant_ids: set[str], cutoff: int) -> float:
    """Fraction of the judged-relevant profiles retrieved within the cutoff."""
    return sum(profile_id in relevant_ids for profile_id in ranking[:cutoff]) / len(relevant_ids)


def _bottom_intrusion_at_5(
    query: dict[str, Any],
    ranking: list[str],
) -> float | None:
    """Count of judged-bad (expected_bottom) profiles in the top five."""
    judged_bottom = set(query["expected_bottom"])
    if not judged_bottom:
        return None
    return float(sum(profile_id in judged_bottom for profile_id in ranking[:5]))


def _query_pr_metrics(
    query: dict[str, Any],
    ranking: list[str],
) -> dict[str, float]:
    """Precision and recall family for one query at the preset cutoffs."""
    relevant_ids = set(query["expected_top"])
    metrics: dict[str, float] = {}
    for cutoff in PRECISION_RECALL_CUTOFFS:
        metrics[f"Precision@{cutoff}"] = _precision_at(ranking, relevant_ids, cutoff)
        metrics[f"Recall@{cutoff}"] = _recall_at(ranking, relevant_ids, cutoff)
    metrics["MAP@10"] = _average_precision_at_10(ranking, relevant_ids)
    return metrics


def _aggregate(
    rankings: dict[str, list[str]],
    queries: list[dict[str, Any]],
) -> dict[str, float | None]:
    """Macro-average the precision/recall metrics plus supporting diagnostics."""
    pr_values = [_query_pr_metrics(query, rankings[query["id"]]) for query in queries]
    bottom_values = [
        _bottom_intrusion_at_5(query, rankings[query["id"]]) for query in queries
    ]
    bottom_scored = [value for value in bottom_values if value is not None]

    aggregated: dict[str, float | None] = {}
    for cutoff in PRECISION_RECALL_CUTOFFS:
        aggregated[f"Precision@{cutoff}"] = sum(v[f"Precision@{cutoff}"] for v in pr_values) / len(pr_values)
        aggregated[f"Recall@{cutoff}"] = sum(v[f"Recall@{cutoff}"] for v in pr_values) / len(pr_values)
    aggregated["MAP@10"] = sum(v["MAP@10"] for v in pr_values) / len(pr_values)
    aggregated["Bottom intrusion@5 (rate)"] = (
        sum(bool(v) for v in bottom_scored) / len(bottom_scored) if bottom_scored else None
    )
    return aggregated


def _format_metric(value: float | None) -> str:
    """Format a metric for plain-text tables, showing missing values as n/a."""
    return "n/a" if value is None else f"{value:.3f}"


def _text_table(headers: list[str], rows: list[list[str]]) -> str:
    """Align tabular values into readable plain text without third-party packages."""
    values = [[str(value).replace("\n", " ") for value in row] for row in rows]
    widths = [
        max(len(headers[column_index]), *(len(row[column_index]) for row in values))
        for column_index in range(len(headers))
    ]
    header_line = "  ".join(
        header.ljust(widths[index]) for index, header in enumerate(headers)
    )
    separator_line = "  ".join("-" * width for width in widths)
    body_lines = [
        "  ".join(value.ljust(widths[index]) for index, value in enumerate(row))
        for row in values
    ]
    return "\n".join([header_line, separator_line, *body_lines])


def _category_breakdown(
    rankings: dict[str, list[str]],
) -> dict[tuple[str, str], dict[str, float | None]]:
    """Metrics for each of the 36 (religion x politics) categories."""
    breakdown: dict[tuple[str, str], dict[str, float | None]] = {}
    for cell in ALL_CELLS:
        cell_queries = [query for query in QUERIES if _query_cell(query) == cell]
        if not cell_queries:
            continue
        breakdown[cell] = _aggregate(rankings, cell_queries)
    return breakdown


def _misclassified_queries(
    classifications: dict[str, dict[str, str] | None],
) -> list[tuple[str, tuple[str, str], tuple[str, str] | None]]:
    """Every query the LLM placed outside its target category (or failed on),
    as (query_id, target_cell, predicted_cell_or_None)."""
    audit = []
    for query in QUERIES:
        target = _query_cell(query)
        prediction = classifications[query["id"]]
        predicted = (
            (prediction["religion_tier"], prediction["politics_tier"])
            if prediction is not None
            else None
        )
        if predicted != target:
            audit.append((query["id"], target, predicted))
    return audit


def _build_text_report(
    rankings: dict[str, list[str]],
    classifications: dict[str, dict[str, str] | None],
    llm_failure_count: int,
) -> str:
    """Build the Precision@5-focused plain-text report with per-category tables."""
    overall = _aggregate(rankings, QUERIES)

    bottom_judgment_count = sum(bool(query["expected_bottom"]) for query in QUERIES)
    misclassifications = _misclassified_queries(classifications)
    breakdown = _category_breakdown(rankings)

    headline_dashes = "-" * (len("HEADLINE: ") + len(PRIMARY_METRIC))
    detail_dashes = "-" * (len("PRIMARY METRIC DETAIL: ") + len(PRIMARY_METRIC))

    lines = [
        "SEARCH EVALUATION RESULTS (PRECISION@5 FOCUS)",
        "=============================================",
        "",
        f"HEADLINE: {PRIMARY_METRIC}",
        headline_dashes,
        "",
    ]
    lines.append(
        _text_table(
            ["System", PRIMARY_METRIC],
            [[LLM_SYSTEM_NAME, _format_metric(overall[PRIMARY_METRIC])]],
        )
    )
    lines.extend(
        [
            "",
            "SUMMARY",
            "-------",
            "",
            (
                f"Evaluation on {len(PROFILES)} fictional therapist profiles and "
                f"{len(QUERIES)} hand-authored queries — exactly "
                f"{QUERIES_PER_CELL} per (religion x politics) cell, covering all "
                f"{len(ALL_CELLS)} categories of the profile grid. The evaluated "
                "system is the app's primary ranking: it classifies each query "
                f"into the grid with a local LLM ('{LLM_SYSTEM_NAME}', temperature "
                "0, JSON-schema structured output served by Ollama) and returns "
                "that cell's profiles first, ordered by stable ID. LLM responses "
                "are cached on disk, so reruns are deterministic; "
                f"{llm_failure_count} of {len(QUERIES)} queries could not be "
                "classified — mirroring the app, those searches are blocked, so "
                "they receive an empty ranking and score zero on every metric. "
                f"{PRIMARY_METRIC} is the primary metric because the app displays "
                "exactly five profiles per search; recall, MAP, and bottom "
                "intrusion are supporting diagnostics. Because each cell holds "
                "exactly five profiles, the system's Precision@5 equals its "
                "per-query cell-prediction accuracy (1.0 when the predicted cell "
                "matches the query's target category, 0 otherwise); the "
                "per-category tables below show the results for each of the 36 "
                "categories individually, and the misclassification audit names "
                "every query the LLM placed in the wrong category "
                f"({len(misclassifications)} of {len(QUERIES)}). The religious "
                "axis is Christian-only; the data is fictional and preliminary."
            ),
            "",
            (
                "Judgment conventions: expected_top IDs are equally relevant binary "
                "judgments; unlisted profiles are unjudged but count against precision "
                "when returned in the cutoff window; recall denominators use each "
                "query's full expected_top list; expected_bottom IDs are measured "
                f"separately as top-five intrusions ({bottom_judgment_count} of "
                f"{len(QUERIES)} queries have bottom judgments)."
            ),
            "",
            f"PRIMARY METRIC DETAIL: {PRIMARY_METRIC}",
            detail_dashes,
            "",
        ]
    )
    lines.append(
        _text_table(
            ["System", "Cutoff", "Precision"],
            [
                [
                    LLM_SYSTEM_NAME,
                    f"@{cutoff}",
                    _format_metric(overall[f"Precision@{cutoff}"]),
                ]
                for cutoff in PRECISION_RECALL_CUTOFFS
            ],
        )
    )
    lines.extend(
        [
            "",
            f"OVERALL SUMMARY TABLE (macro-averaged over {len(QUERIES)} queries)",
            "---------------------------------------------------------------",
            "",
        ]
    )
    # Column order leads with the primary metric, then the remaining cutoffs.
    summary_headers = [
        "System",
        PRIMARY_METRIC,
        *[f"P@{c}" for c in PRECISION_RECALL_CUTOFFS if c != 5],
        *[f"R@{c}" for c in PRECISION_RECALL_CUTOFFS],
        "MAP@10",
        "Bot-intr@5",
    ]
    summary_row = [
        LLM_SYSTEM_NAME,
        _format_metric(overall["Precision@5"]),
        *[
            _format_metric(overall[f"Precision@{c}"])
            for c in PRECISION_RECALL_CUTOFFS
            if c != 5
        ],
        *[_format_metric(overall[f"Recall@{c}"]) for c in PRECISION_RECALL_CUTOFFS],
        _format_metric(overall["MAP@10"]),
        _format_metric(overall["Bottom intrusion@5 (rate)"]),
    ]
    lines.append(_text_table(summary_headers, [summary_row]))

    lines.extend(
        [
            "",
            f"PER-CATEGORY {PRIMARY_METRIC} (all {len(ALL_CELLS)} categories, "
            f"{QUERIES_PER_CELL} queries each)",
            "---------------------------------------------------------------",
            "",
        ]
    )
    category_headline_rows: list[list[str]] = []
    for cell in ALL_CELLS:
        if cell not in breakdown:
            continue
        category_headline_rows.append(
            [
                cell[0],
                cell[1].removeprefix("pol_"),
                _format_metric(breakdown[cell]["Precision@5"]),
            ]
        )
    lines.append(
        _text_table(["Religion", "Politics", "P@5"], category_headline_rows)
    )

    lines.extend(
        [
            "",
            f"PER-CATEGORY METRICS ({QUERIES_PER_CELL} queries per category)",
            "--------------------------------------------------------------",
            "",
        ]
    )
    category_rows: list[list[str]] = []
    for cell in ALL_CELLS:
        if cell not in breakdown:
            continue
        metrics = breakdown[cell]
        category_rows.append(
            [
                cell[0],
                cell[1].removeprefix("pol_"),
                _format_metric(metrics["Precision@5"]),
                _format_metric(metrics["Recall@5"]),
                _format_metric(metrics["MAP@10"]),
                _format_metric(metrics["Bottom intrusion@5 (rate)"]),
            ]
        )
    lines.append(
        _text_table(
            [
                "Religion",
                "Politics",
                "Precision@5",
                "Recall@5",
                "MAP@10",
                "Bot-intr@5",
            ],
            category_rows,
        )
    )

    lines.extend(
        [
            "",
            "LLM MISCLASSIFICATION AUDIT",
            "---------------------------",
            "",
        ]
    )
    if misclassifications:
        audit_rows = [
            [
                query_id,
                _cell_name(target),
                (
                    _cell_name(predicted)
                    if predicted is not None
                    else "n/a (classification failed; search blocked)"
                ),
            ]
            for query_id, target, predicted in misclassifications
        ]
        lines.append(
            _text_table(["Query", "Target category", "Predicted category"], audit_rows)
        )
    else:
        lines.append(
            "None — every query was classified into its target category."
        )

    lines.extend(
        [
            "",
            "ENVIRONMENT",
            "-----------",
            f"Python {sys.version.split()[0]}, ranking LLM {LLM_MODEL_NAME} via Ollama.",
            "",
            "REPRODUCTION",
            "------------",
            "Prerequisites: requirements installed, Ollama running (`ollama serve`) "
            f"with the model pulled (`ollama pull {LLM_MODEL_NAME}`).",
            "    python evaluate.py",
            "Writes results.txt; LLM answers are cached in "
            ".llm_classification_cache.json (delete it to re-ask).",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    """Classify all queries with the Ollama LLM, then write the plain-text report."""
    if not QUERIES or not PROFILES:
        raise SystemExit("The profile corpus and query set must not be empty.")

    print(f"Classifying {len(QUERIES)} queries with the Ollama LLM...", file=sys.stderr)
    classifications = classify_queries(QUERIES, progress_prefix="  ")
    llm_failure_count = sum(prediction is None for prediction in classifications.values())
    if llm_failure_count:
        print(
            f"Warning: {llm_failure_count} queries failed classification and score "
            "zero (the app blocks those searches). Is Ollama running?",
            file=sys.stderr,
        )
    rankings = _rank_llm(classifications)

    report_path = Path(__file__).with_name("results.txt")
    report_path.write_text(
        _build_text_report(rankings, classifications, llm_failure_count),
        encoding="utf-8",
    )
    print(f"Wrote {report_path.name}", file=sys.stderr)


if __name__ == "__main__":
    main()

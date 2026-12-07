# Shared category definitions, grid helpers, ranking, and match labeling for
# the app and evaluator. The embedding-based worldview scoring has been
# removed; ranking is driven entirely by the LLM's tier classification.
from __future__ import annotations

from typing import Any

from data.profiles import PROFILES

# App semantics: the worldview toggle is binary.
#   Off -> no worldview sensitivity; profiles are returned in stable-ID order.
#   On  -> worldview alignment is the sole ranking criterion at 100%; there is
#          no concern-fit term, because every therapist treats depression and
#          anxiety equally well.
# Ranking path (toggle on): a local LLM (llm_classify.py) classifies the query
# into one religion tier and one politics tier; the matching cell's profiles
# are returned first in stable-ID order. If the LLM is unavailable, the app
# blocks the search with an error — there is no fallback ranking.
# Ranking ALWAYS uses both axes. There is no focus setting: the LLM predicts
# exactly one tier per axis, and a result matches on whichever axes its
# category shares with the prediction.

# Category-level descriptions passed to the LLM classifier as its label
# glossary. All profiles sharing a tag share the same category; ranking
# differentiates only between categories.
# Scope note: the religious axis covers Christianity only, across any
# denomination (Baptist, Catholic, Lutheran, Pentecostal, Methodist, Episcopal,
# Anglican, nondenominational, etc.). Non-Christian world religions are out of
# scope for this prototype; covering them meaningfully would require a much
# larger corpus and query set. "Ambiguous" here means Christian-adjacent
# seeking: deconstructing, between denominations, post-church, or uncertain.
RELIGION_DESCRIPTIONS = {
    "faith_strong": (
        "Christian faith-integrated therapy where belief in Christ is central; "
        "any denomination — Baptist, Catholic, Lutheran, Pentecostal, Methodist, "
        "Episcopal, nondenominational. Prayer, Scripture, or biblical teaching "
        "may guide counseling."
    ),
    "faith_nominal": (
        "A therapist raised in or loosely affiliated with a Christian "
        "denomination; faith is part of their background, optional in sessions, "
        "and not imposed on clients."
    ),
    "neutral": (
        "A therapist with no religious agenda in treatment; clients of any "
        "belief or none receive the same care."
    ),
    "secular_strong": (
        "Explicitly secular, non-religious therapy. Religious frameworks are "
        "not used in treatment."
    ),
    "ambiguous": (
        "A Christian-adjacent, spiritually open therapist: deconstructing, "
        "between denominations, post-church, or comfortable with faith and "
        "doubt without imposing one tradition."
    ),
    "faint": (
        "A clinical practice with little or no stated religious emphasis; "
        "belief rarely comes up."
    ),
}

POLITICS_DESCRIPTIONS = {
    "pol_far_conservative": (
        "A therapist whose practice is openly aligned with Trump-era populist "
        "conservatism; America-first, MAGA patriotic values are welcome and shared."
    ),
    "pol_conservative": (
        "A conservative therapist with traditional Republican values, "
        "open about a right-leaning outlook when it matters to clients."
    ),
    "pol_moderate_conservative": (
        "A moderately conservative therapist who leans right but keeps "
        "most political talk out of sessions."
    ),
    "pol_nonpolitical": (
        "A politically neutral therapist with no partisan agenda; "
        "politics stays out of the room entirely."
    ),
    "pol_moderate_liberal": (
        "A moderately liberal therapist with progressive-leaning values, "
        "respectful of clients who see things differently."
    ),
    "pol_far_liberal": (
        "An explicitly progressive, far-left liberal therapist; "
        "social-justice and anti-Trump convictions are open in the practice."
    ),
}

# Corpus layout: profiles are numbered t001-t180, grouped religion-major.
# Each (religion x politics) cell holds PROFILES_PER_CELL profiles, and each
# religion tier spans all 6 politics cells. The cell index is therefore
# (profile_number - 1) // PROFILES_PER_CELL, with the religion tier at
# cell // len(POLITICS_TIERS) and the politics tier at cell % len(POLITICS_TIERS).
# Profile records themselves carry only {"id", "bio"} -- no category fields
# so categories are derived from these IDs.
PROFILES_PER_CELL = 5

RELIGION_TIERS = (
    "faith_strong",
    "faith_nominal",
    "neutral",
    "secular_strong",
    "ambiguous",
    "faint",
)

POLITICS_TIERS = (
    "pol_far_conservative",
    "pol_conservative",
    "pol_moderate_conservative",
    "pol_nonpolitical",
    "pol_moderate_liberal",
    "pol_far_liberal",
)


def profile_display_text(profile: dict[str, Any]) -> str:
    """Return the profile text shown to users and indexed by the BM25 baseline.

    Project assumptions: every profile is fully qualified (credentials omitted,
    irrelevant), every therapist treats both depression and anxiety equally well,
    and profiles are anonymous (no names). Bios carry denominational and
    political worldview cues; under category-based ranking they are display
    text only, not a ranking signal.
    """
    return profile["bio"]


def profile_number(profile: dict[str, Any]) -> int:
    """Return the public ordinal number (1-based) derived from the stable profile ID."""
    return int(profile["id"][1:])


def profile_label(profile: dict[str, Any]) -> str:
    """Return the anonymous display label, e.g. 'Therapist 42'."""
    return f"Therapist {profile_number(profile)}"


def profile_categories(profile: dict[str, Any]) -> tuple[str, str]:
    """Return (religion_tier, politics_tier) for a profile, derived from its ID.

    Profiles carry no explicit category fields, so the sequential t001-t180
    grid layout in profiles.py is the source of truth: 5 profiles per cell,
    politics varying fastest within each religion tier.
    """
    cell = (profile_number(profile) - 1) // PROFILES_PER_CELL
    religion = RELIGION_TIERS[cell // len(POLITICS_TIERS)]
    politics = POLITICS_TIERS[cell % len(POLITICS_TIERS)]
    return religion, politics


def rank_profiles(predicted: dict[str, str] | None = None) -> list[int]:
    """Order profile indices for display and evaluation.

    With a predicted (religion_tier, politics_tier) cell from the LLM
    classifier, the cell's profiles come first in stable-ID order (the app
    shows five, exactly the cell size), then every remaining profile, also in
    stable-ID order. Without a prediction, this is simply stable-ID order —
    the worldview-off display. Note that there is no fallback scoring: callers
    are expected to block the search when classification fails.
    """
    if predicted is None:
        return sorted(range(len(PROFILES)), key=lambda index: PROFILES[index]["id"])

    target = (predicted["religion_tier"], predicted["politics_tier"])
    cell_indices = [
        index
        for index in range(len(PROFILES))
        if profile_categories(PROFILES[index]) == target
    ]
    # Grid layout guarantees cell members are contiguous and ascending by ID.
    cell_set = set(cell_indices)
    remaining = [
        index
        for index in range(len(PROFILES))
        if index not in cell_set
    ]
    return cell_indices + remaining


def match_axes(profile: dict[str, Any], predicted: dict[str, str]) -> str:
    """State which worldview axes a result shares with the predicted category.

    Compares the profile's ID-derived (religion, politics) tiers against the
    LLM's prediction and returns 'religion and politics', 'religion',
    'politics', or 'neither'. It is a statement about category membership, not a
    similarity score or a measure of clinical quality.
    """
    religion_tier, politics_tier = profile_categories(profile)
    religion_matches = religion_tier == predicted["religion_tier"]
    politics_matches = politics_tier == predicted["politics_tier"]
    if religion_matches and politics_matches:
        return "religion and politics"
    if religion_matches:
        return "religion"
    if politics_matches:
        return "politics"
    return "neither"

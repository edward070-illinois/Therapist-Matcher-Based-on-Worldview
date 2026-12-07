# Therapist Search Prototype

A proof-of-concept search tool for people who have decided to seek counseling and want a therapist whose approach to Christianity and politics fits their preferences. Users describe their needs in natural language; a local LLM reads the description and classifies it into the corpus's religion and politics categories (with a JSON-schema-constrained response via Ollama); the app shows the 5 profiles of the matching category first, each labeled by whether it matched on religion, politics, both, or neither. Each search returns the top 5 profiles.

## Project Assumptions

**All therapists are equally qualified.** Credentials are irrelevant: not stored, not shown, not scored.
**All therapists treat both depression and anxiety, and treat them equally well.** Concern fit is therefore not a selection criterion — no ranking weight comes from the concerns themselves. The only ranked signal is worldview alignment.
**The religious axis considers Christianity only, across any denomination** — Baptist, Catholic, Lutheran, Pentecostal, Methodist, Episcopal, Anglican, nondenominational, etc. Representing every world religion fairly would require a far larger corpus and query set for meaningful statistical coverage, so non-Christian worldviews are out of scope for this prototype. Within this scope, "ambiguous" profiles are Christian-adjacent seekers: deconstructing, between denominations, post-church, or uncertain.
**Profiles are anonymous.** Therapists appear only as "Therapist 1" through "Therapist 180". Internal IDs (`t001`-`t180`) exist only so the evaluation answer key can reference profiles.
**Ranking always uses both axes.** The LLM predicts exactly one religion tier and one politics tier per query; the user has no per-axis focus control. The worldview toggle itself is binary, and "on" means 100%: the predicted category is the sole ranking criterion with no weight blending. Off: no sensitivity to religion or politics, and every profile is returned equally.
**Five results per search.** The app displays the top 5 profiles, which is why the evaluation treats Precision@5 as its primary metric.
**No fallback ranking.** The embedding-based scoring of earlier versions has been removed. If Ollama is unreachable or the LLM returns an invalid response, the search is blocked with an error message telling the user to start Ollama; the app never guesses a ranking without the LLM.
**Fictional data only.** All 180 profiles are fictional; the app demonstrates a matching approach and makes no claims about real therapists or directories.

## Corpus Design: 180 Profiles

180 anonymous profiles in a 6 X 6 X 5 grid: six religion tiers, six politics tiers, five profiles per (religion X politics) cell. Profile records carry only `id` and `bio` — categories are derived from the sequential ID using the grid layout (5 profiles per cell, politics varying fastest within each religion tier).

**Religion tiers (30 profiles each, Christianity only):**

`faith_strong` — belief is central; prayer and Scripture may guide counseling. Denominational variety spans Baptist, nondenominational, Methodist, Reformed, Episcopalian, Quaker, Pentecostal, Missouri-Synod Lutheran, Catholic, UCC, Anglican, Church of Christ, Presbyterian, and Wesleyan traditions.
`faith_nominal` — raised in a Christian denomination (Catholic, Lutheran, Methodist, Episcopalian, evangelical, Baptist, Presbyterian, Pentecostal, Congregationalist, Anglican); faith is background, optional in sessions.
`neutral` — no religious program in treatment.
`secular_strong` — explicitly non-religious therapy.
`ambiguous` — Christian-adjacent seekers: deconstructing, between denominations, post-church, quiet churchgoers, mystics outside membership.
`faint` — clinical focus, belief rarely comes up.

**Politics tiers (30 profiles each):**

`pol_far_conservative` - MAGA / "love Trump"
`pol_conservative` - "proud republican", "extremely conservative"
`pol_moderate_conservative` - "moderate republican", "moderately conservative"
`pol_nonpolitical` - "I hate politics"
`pol_moderate_liberal` - "democrat", "moderate democrat"
`pol_far_liberal` - "extremely liberal", anti-Trump / "Trump derangement syndrome" client framing

**Grid layout (profile ID ranges per cell):**


| Religion \ Politics | far_consv | consv | mod_consv | nonpol | mod_lib | far_lib |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **faith_strong** | t001-t005 | t006-t010 | t011-t015 | t016-t020 | t021-t025 | t026-t030 |
| **faith_nominal** | t031-t035 | t036-t040 | t041-t045 | t046-t050 | t051-t055 | t056-t060 |
| **neutral** | t061-t065 | t066-t070 | t071-t075 | t076-t080 | t081-t085 | t086-t090 |
| **secular_strong** | t091-t095 | t096-t100 | t101-t105 | t106-t110 | t111-t115 | t116-t120 |
| **ambiguous** | t121-t125 | t126-t130 | t131-t135 | t136-t140 | t141-t145 | t146-t150 |
| **faint** | t151-t155 | t156-t160 | t161-t165 | t166-t170 | t171-t175 | t176-t180 |


Bios describe depression/anxiety care and carry the denominational and political cues; under category-based ranking they are display text, not a ranking signal.

## Query Set: 108 Queries

The answer key (`data/queries.py`) contains 108 queries — exactly 3 for each of the 36 corpus cells:

**Structure.** Queries are numbered `q001`-`q108` in the same religion-major order as the profile grid (politics varying fastest), so each query's target cell derives from its ID: cell = (query_number - 1) // 3.
**Wording.** Every query is short and direct, states a preference on both the religious and political axes, and names a depression or anxiety concern. The three queries within a cell use varied phrasings rather than paraphrases.
**`expected_top`** — the 5 profiles of the cell the query targets, all judged equally relevant.
**`expected_bottom`** — 2-4 profiles from the diagonally opposite cell, mismatched on both axes; for nonpolitical cells, loud extremes (devotion-heavy or polemic profiles) count as mismatches.
**`notes`** — records the cell key (e.g. `cell: fs x fc`).
Unlisted profiles are unjudged, not necessarily a bad match.
All queries are Christian-scoped: devotion, church background, denominations, deconstruction, and leaving church all refer to Christianity.

## How a Search Works

1. The user describes their concerns and preferences in a text box.
2. **With the toggle on**, a local LLM served by Ollama classifies the query into exactly one religion tier and one politics tier, using JSON-schema-constrained output (`format` in the Ollama chat API) restricted to the 12 tier names; temperature is 0. The LLM's choice is shown to the user.
3. The 5 profiles of the predicted (religion X politics) cell are returned in stable-ID order — exactly the top 5 displayed.
4. **If Ollama is unreachable or the LLM returns an invalid response after retries, the search is blocked**: the app shows an error explaining that the local LLM is unavailable and how to start it. There is no fallback ranking.
5. **With the toggle off**, every profile is returned in stable-ID order (the first 5 profiles are shown) with a notice that no worldview sensitivity is applied.
6. Each result is labeled **"Matches: religion and politics / religion / politics / neither"** by comparing the profile's ID-derived tiers with the LLM's predicted tiers. These labels state category membership, not similarity percentages or clinical quality.
7. LLM classifications are cached on disk (`.llm_classification_cache.json`), keyed by model and query text, so repeated searches and evaluation reruns are deterministic.

A persistent notice displays U.S. crisis resources: call or text 988, or call 911 in immediate danger. The app is not a clinical assessment tool and does not diagnose or assess emergencies.

## Project Files

`main.py` — Streamlit interface: query box, worldview on/off toggle, LLM-based ranking (search blocked with an error when the LLM is unavailable), top-5 results with predicted-category caption, match labels, crisis notice.
`search_core.py` — Shared core: religion/politics category descriptions (also the LLM's label glossary), category derivation from profile IDs, `rank_profiles` (predicted-cell-first ordering, stable-ID order otherwise), and `match_axes` tier-comparison labeling.
`llm_classify.py` — Ollama chat client: system prompt with the 12 tier glossaries and classification guidance, JSON-schema structured output, temperature 0, retry logic, and a disk cache. Standard library only.
`evaluate.py` — Precision@5-focused evaluation runner: classifies all 108 queries with the app's LLM tier classification and reports a Precision@5 headline, Precision@3/5/10, Recall@3/5/10, MAP@10, and bottom-intrusion@5 overall; **per-category results for each of the 36 (religion X politics) categories** (3 queries each); and a misclassification audit naming every query the LLM placed in the wrong category. Writes `results.txt`.
`data/profiles.py` - 180 anonymous profiles (`id`, `bio`) in the 6 X 6 X 5 religion/politics grid with depression/anxiety bios.
`data/queries.py` - 108 Christian-scoped queries (3 per grid cell) with expected_top, expected_bottom, and notes.
`results.txt` - Most recent recorded evaluation output, reflecting the current corpus, query set, and systems.
`.llm_classification_cache.json` - Auto-generated cache of LLM tier predictions (safe to delete; regenerated on demand).

## Requirements

Python 3.12
[Ollama](https://ollama.com) running locally, with a classification model pulled:

```bash
ollama serve
ollama pull llama3.1:8b
```

For Ubuntu or Debian:

```bash
sudo apt update
sudo apt install -y python3.12 python3.12-venv
```

## Install Python Dependencies

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

No new pip dependencies were added for the LLM ranking — `llm_classify.py` uses only the Python standard library and talks to Ollama's HTTP API. The evaluator likewise needs only the standard library, the app modules, and Ollama — no Java toolchain is required.

## Run the Search App

```bash
streamlit run main.py
```

Ensure Ollama is running and the model named in `llm_classify.py` (`LLM_MODEL_NAME`) is pulled. Without Ollama, searches with the worldview toggle on are blocked with an error until Ollama is started (there is no embedding fallback). The worldview-off toggle still lists profiles without requiring the LLM.

## Regenerate the Evaluation

Run from the project root, with Ollama serving the model:

```bash
python evaluate.py
```

The evaluation centers on **Precision@5**, matching the five results the app displays per search: a headline P@5, plus Precision@k and Recall@k at cutoffs 3, 5, and 10 and MAP@10 — reported overall (108 queries macro-averaged), **per category** (all 36 religion X politics categories, 3 queries each), with bottom-intrusion@5 as a supporting diagnostic; a misclassification audit lists every query the LLM placed outside its target category, with the target and predicted category, so the system-prompt guidance in `llm_classify.py` can be refined accordingly.

Because the LLM system's ranking places the predicted cell's profiles first, its Precision@5 is 1.0 for every correctly classified query and 0 for every misclassified one (the cell is exactly 5 profiles): the headline P@5 equals the cell-prediction accuracy. Mirroring the app's blocked search, queries that fail classification receive an empty ranking and score zero. The first run classifies all 108 queries through Ollama and caches them; subsequent runs reuse the cache and are free. Delete `.llm_classification_cache.json` to re-ask the LLM (e.g., after changing the model or prompt).

Because the data is fictional, results are a proof of concept, not a real-world performance claim.

## Verify

With `.venv` activated:

```bash
python -c "import sys; from importlib.metadata import version; assert sys.version_info[:2] == (3, 12); assert version('streamlit') == '1.66.0'; print('Python 3.12 and Streamlit 1.66.0 verified')"
curl -s http://localhost:11434/api/tags   # confirms Ollama is up and shows pulled models
python -m pip check
```

When opening a new terminal, activate the environment again:

```bash
source .venv/bin/activate
```

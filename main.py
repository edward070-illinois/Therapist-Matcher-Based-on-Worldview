# Streamlit interface for searching and ranking fictional therapist profiles.
# Ranking routes through a local Ollama LLM that classifies the query into a
# religion tier and a politics tier (structured JSON output). The embedding
# model has been removed entirely: there is no fallback ranking — when the
# LLM is unavailable, the search is blocked with an error — and results are
# labeled by which axes (religion, politics, both, neither) match the
# predicted category instead of by match percentages.
from __future__ import annotations

import streamlit as st

from data.profiles import PROFILES
from llm_classify import LLM_MODEL_NAME, classify_query
from search_core import match_axes, profile_label, rank_profiles

# Number of therapist profiles to display per search.
TOP_N = 5

st.set_page_config(page_title="Therapist Search", page_icon="T", layout="wide")
st.markdown(
	"""
	<style>
	.stApp {
		background: linear-gradient(180deg, #f4f8f5 0, #ffffff 25rem);
		color: #20312d;
	}
	h1, h2, h3 { font-family: Georgia, 'Times New Roman', serif; }
	[data-testid="stAppViewContainer"] { padding-bottom: 5.4rem; }
	[data-testid="stVerticalBlockBorderWrapper"] {
		border-color: #d8e2dc;
		border-radius: 4px;
	}
	.crisis-banner {
		position: fixed;
		z-index: 999999;
		right: 0;
		bottom: 0;
		left: 0;
		padding: 0.85rem 1.25rem;
		border-top: 3px solid #b84b3b;
		background: #fff8f4;
		color: #382a27;
		font-size: 0.95rem;
		text-align: center;
		box-shadow: 0 -3px 14px rgba(27, 43, 37, 0.12);
	}
	.crisis-banner a { color: #87392f; font-weight: 700; }
	.match-chip {
		display: inline-block;
		padding: 0.15rem 0.6rem;
		border: 1px solid #d8e2dc;
		border-radius: 999px;
		background: #eef4f0;
		color: #20312d;
		font-size: 0.8rem;
	}
	</style>
	""",
	unsafe_allow_html=True,
)

st.title("Therapist Search")
st.caption("Fictional-profile matching prototype. Results are not clinical advice or an emergency assessment.")
# Project assumptions, stated prominently.
st.caption(
	"All fictional therapists in this directory are fully qualified and all treat depression and "
	"anxiety equally well, so those factors play no role in choosing. Profiles are anonymous, shown "
	"only as numbers. Ranking is based on religious and political worldview alignment only."
)

with st.sidebar:
	st.subheader("Ranking")
	# Worldview alignment is a simple on/off button. On: ranking uses the LLM's
	# worldview classification. Off: no worldview sensitivity and every profile
	# is returned in stable-ID order.
	worldview_enabled = st.toggle(
		"Worldview alignment",
		value=True,
		help=(
			"On: a local LLM reads your description and shows therapists from the "
			"matching worldview category. Off: no sensitivity to religion or "
			"politics — every profile is returned equally."
		),
	)
	st.caption(
		f"Ranking uses a local LLM ({LLM_MODEL_NAME} via Ollama) to read your "
		"description and pick the matching worldview categories. Searches are "
		"blocked until Ollama is running — there is no fallback ranking."
	)

query_text = st.text_area(
	"What are you looking for in a therapist? (depression or anxiety concerns)",
	height=120,
	placeholder="Describe your depression or anxiety concerns and any religious or political preferences.",
)
search_clicked = st.button("Search therapists", type="primary")

if "submitted_query" not in st.session_state:
	st.session_state.submitted_query = ""
if search_clicked:
	st.session_state.submitted_query = query_text.strip()

submitted_query = st.session_state.submitted_query

if submitted_query:
	if worldview_enabled:
		with st.spinner("Reading your description with the local LLM..."):
			prediction = classify_query(submitted_query)
		if prediction is None:
			# The app blocks the search: without the LLM there is no ranking.
			st.error(
				"Could not classify your description: the local LLM (Ollama) is "
				"unreachable or returned an invalid response."
			)
			st.info(
				f"Start Ollama with `ollama serve`, pull the model "
				f"(`ollama pull {LLM_MODEL_NAME}`), then search again."
			)
		else:
			ranked_indices = rank_profiles(prediction)[:TOP_N]
			st.subheader(f"Top {len(ranked_indices)} profiles ranked by worldview alignment")
			st.caption(
				f"Your description was read as: religion "
				f"**{prediction['religion_tier']}** and politics "
				f"**{prediction['politics_tier']}** — showing therapists from that "
				"matching category first."
			)
			st.caption(
				"Profiles are matched on both religion and politics. Match labels "
				"state which worldview axes your chosen category shares with each "
				"therapist; they are not clinical quality measures."
			)
			for rank, profile_index in enumerate(ranked_indices, start=1):
				profile = PROFILES[profile_index]
				label = match_axes(profile, prediction)
				with st.container(border=True):
					st.markdown(f"**{rank}. {profile_label(profile)}**")
					st.markdown(
						f'<span class="match-chip">Matches: {label}</span>',
						unsafe_allow_html=True,
					)
					st.write(profile["bio"])
	else:
		ranked_indices = rank_profiles()[:TOP_N]
		st.subheader(f"{len(ranked_indices)} profiles")
		st.info(
			"Worldview alignment is off: there is no sensitivity to religion or "
			"politics and every profile is returned equally. Showing the first "
			f"{TOP_N} profiles."
		)
		for rank, profile_index in enumerate(ranked_indices, start=1):
			profile = PROFILES[profile_index]
			with st.container(border=True):
				st.markdown(f"**{rank}. {profile_label(profile)}**")
				st.write(profile["bio"])
else:
	st.info("Enter a description to see ranked therapist profiles.")

# Keep the crisis notice outside search conditionals so it appears before and after every search.
st.markdown(
	'<div class="crisis-banner" role="note"><strong>Need immediate support in the U.S.?</strong> '
	'Call or text <a href="sms:988">988</a> for the Suicide &amp; Crisis Lifeline. '
	'For immediate danger, call <a href="tel:911">911</a>.</div>',
	unsafe_allow_html=True,
)

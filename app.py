from core.job_post import create_job_post
import streamlit as st
import pandas as pd
from core.parser import parse_resume
from core.screener import rank_candidates

st.set_page_config(page_title="AI HR Recruiter", page_icon="🧑‍💼", layout="wide")
st.title("🧑‍💼 AI HR Recruiter Agent")

tab1, tab2 = st.tabs(["📄 Resume Screening", "📢 Job Posting"])

with tab1:
    # --- Sidebar-style controls ---
    st.subheader("1. Role details")
    jd = st.text_area("Paste the Job Description", height=200)

    st.subheader("2. Upload resumes")
    files = st.file_uploader("PDF, DOCX or TXT", type=["pdf", "docx", "txt"],
                             accept_multiple_files=True)

    st.subheader("3. What matters more?")
    skills_weight = st.slider("Skills weight (%)", 0, 100, 60)
    exp_weight = 100 - skills_weight
    st.caption(f"Skills {skills_weight}% / Experience {exp_weight}%")

    if st.button("Find best candidates", type="primary"):
        if not jd.strip() or not files:
            st.warning("Please add a job description and at least one resume.")
        else:
            resumes, skipped = {}, []
            for f in files:
                try:
                    text = parse_resume(f, f.name)
                    if len(text) < 50:
                        skipped.append(f"{f.name} (no readable text, maybe a scanned PDF)")
                    else:
                        resumes[f.name] = text
                except Exception as e:
                    skipped.append(f"{f.name} ({e})")

            with st.spinner(f"Analysing {len(resumes)} resumes..."):
                results, failed = rank_candidates(jd, resumes,
                                                  skills_weight / 100, exp_weight / 100)
            st.session_state["results"] = results
            st.session_state["problems"] = skipped + [f"{l} ({e})" for l, e in failed]

    # --- Show results ---
    if "results" in st.session_state:
        results = st.session_state["results"]

        for p in st.session_state.get("problems", []):
            st.warning(f"Could not process: {p}")

        st.subheader("Ranked shortlist")
        table = pd.DataFrame([{
            "Rank": i + 1,
            "Candidate": r.candidate_label,
            "Overall": r.overall_score,
            "Skills": r.skills_score,
            "Experience": r.experience_score,
            "Recommendation": r.recommendation,
        } for i, r in enumerate(results)])
        st.dataframe(table, hide_index=True, use_container_width=True)

        st.subheader("Why each candidate was ranked this way")
        for i, r in enumerate(results):
            with st.expander(f"#{i+1}  {r.candidate_label}  |  {r.overall_score}/100  |  {r.recommendation}"):
                st.write(r.reasoning)
                c1, c2 = st.columns(2)
                with c1:
                    st.markdown("**✅ Must-haves matched**")
                    st.write(", ".join(r.matched_must_haves) or "None")
                    st.markdown("**💪 Strengths**")
                    for s in r.strengths:
                        st.write(f"- {s}")
                with c2:
                    st.markdown("**❌ Must-haves missing**")
                    st.write(", ".join(r.missing_must_haves) or "None")
                    st.markdown("**🚩 Red flags**")
                    for s in r.red_flags or ["None found"]:
                        st.write(f"- {s}")
                st.markdown("**🎤 Suggested interview questions**")
                for q in r.interview_questions:
                    st.write(f"- {q}")

with tab2:
    st.subheader("Generate a job posting from a JD")
    jd2 = st.text_area("Paste the Job Description", height=200, key="jd_posting")

    if st.button("Create job posting", type="primary"):
        if not jd2.strip():
            st.warning("Please paste a job description.")
        else:
            with st.spinner("Writing the posting..."):
                try:
                    st.session_state["post"] = create_job_post(jd2)
                except Exception as e:
                    st.error(f"Something went wrong: {e}")

    if "post" in st.session_state:
        p = st.session_state["post"]
        left, right = st.columns([3, 2])

        with left:
            st.markdown(f"## {p['title']}")
            st.write(p["about_role"])
            st.markdown("**Responsibilities**")
            for x in p["responsibilities"]:
                st.write(f"- {x}")
            st.markdown("**Must have**")
            for x in p["must_have"]:
                st.write(f"- {x}")
            st.markdown("**Nice to have**")
            for x in p["nice_to_have"]:
                st.write(f"- {x}")
            st.markdown("**What we offer**")
            for x in p["what_we_offer"]:
                st.write(f"- {x}")
            st.write(f"**Location / type:** {p['location_and_type']}")
            st.write(f"**How to apply:** {p['how_to_apply']}")

        with right:
            st.markdown("### Where to post")
            for i, pl in enumerate(p["platforms"], 1):
                st.markdown(f"**{i}. {pl['name']}**")
                st.caption(pl["reason"])
            st.markdown("### Short social post")
            st.code(p["short_social_post"], language=None)

        plain = f"{p['title']}\n\n{p['about_role']}\n\nResponsibilities:\n" + \
            "\n".join(f"- {x}" for x in p["responsibilities"]) + \
            "\n\nMust have:\n" + "\n".join(f"- {x}" for x in p["must_have"]) + \
            "\n\nNice to have:\n" + "\n".join(f"- {x}" for x in p["nice_to_have"]) + \
            "\n\nWhat we offer:\n" + "\n".join(f"- {x}" for x in p["what_we_offer"]) + \
            f"\n\nLocation / type: {p['location_and_type']}\nHow to apply: {p['how_to_apply']}"
        st.download_button("Download posting as text", plain, file_name="job_posting.txt")
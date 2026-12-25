from core.screener import rank_candidates

jd = """Python Developer Intern. Must have: Python, SQL, basic APIs.
Nice to have: Streamlit, Git, machine learning."""

resumes = {
    "candidate_A.txt": "Built a Flask REST API with SQL database. Python, Git, 2 projects. Final year ECE student.",
    "candidate_B.txt": "Worked on Verilog and Arduino projects. Basic C programming. Interested in embedded systems.",
}

results, failed = rank_candidates(jd, resumes)
for r in results:
    print(r.candidate_label, r.overall_score, r.recommendation)
    print("  ", r.reasoning)
print("Failed:", failed)
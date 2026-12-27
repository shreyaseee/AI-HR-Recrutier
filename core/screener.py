import time
from core.llm import ask_llm
from core.schemas import CandidateEvaluation

PROMPT = """You are an expert technical recruiter. Compare the resume to the job description.

RULES:
- Judge ONLY on skills, experience, projects and education relevance.
- IGNORE name, gender, age, photo, nationality, marital status and college prestige.
- Only credit skills that are clearly evidenced in the resume. Do not assume.
- Extract the must-have and nice-to-have requirements from the job description yourself.
- Flag red flags: employment gaps, vague claims, skill-list with no projects, role mismatch.

Return ONLY JSON with exactly these keys:
{{
  "skills_score": int 0-100,
  "experience_score": int 0-100,
  "matched_must_haves": [str],
  "missing_must_haves": [str],
  "nice_to_haves_matched": [str],
  "strengths": [str],
  "red_flags": [str],
  "reasoning": "2-3 sentences a recruiter can forward to a hiring manager",
  "interview_questions": [str, str, str],
  "recommendation": "Shortlist" or "Maybe" or "Reject"
}}

JOB DESCRIPTION:
{jd}

RESUME:
{resume}
"""


def evaluate_candidate(jd: str, resume_text: str, label: str,
                       w_skills: float = 0.6, w_exp: float = 0.4) -> CandidateEvaluation:
    data = ask_llm(PROMPT.format(jd=jd, resume=resume_text[:12000]))
    ev = CandidateEvaluation(**data)
    ev.candidate_label = label
    total = w_skills + w_exp
    ev.overall_score = round((ev.skills_score * w_skills + ev.experience_score * w_exp) / total)
    return ev


def rank_candidates(jd: str, resumes: dict, w_skills: float = 0.6, w_exp: float = 0.4):
    """resumes = {filename: resume_text}. Returns (ranked list, failed list)."""
    results, failed = [], []
    for label, text in resumes.items():
        try:
            results.append(evaluate_candidate(jd, text, label, w_skills, w_exp))
        except Exception as e:
            failed.append((label, str(e)))
        time.sleep(1)
    results.sort(key=lambda r: r.overall_score, reverse=True)
    return results, failed
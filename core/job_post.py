from core.llm import ask_llm

PLATFORMS = [
    "LinkedIn", "Naukri", "Indeed", "Internshala", "Wellfound",
    "Instahyre", "Cutshort", "foundit", "Company careers page",
    "College placement cells", "GitHub / developer communities",
]

PROMPT = """You are an HR content specialist. From the job description below, write a
ready-to-publish job posting and recommend where to publish it.

RULES:
- Keep facts only from the JD. If salary, location or work mode is not given, do not invent it;
  put "To be shared" instead.
- Use inclusive language. Avoid gendered words and phrases like "rockstar" or "young and energetic".
- Split requirements into must-have and nice-to-have.
- Choose 3-4 platforms ONLY from this list: {platforms}
- Rank the platforms best first, with a one-line reason tied to this role's level, type and audience.

Return ONLY JSON with exactly these keys:
{{
  "title": str,
  "about_role": "2-3 sentences",
  "responsibilities": [str],
  "must_have": [str],
  "nice_to_have": [str],
  "what_we_offer": [str],
  "location_and_type": str,
  "how_to_apply": str,
  "platforms": [{{"name": str, "reason": str}}],
  "short_social_post": "a 2-3 line version for LinkedIn or WhatsApp groups"
}}

JOB DESCRIPTION:
{jd}
"""


def create_job_post(jd: str) -> dict:
    return ask_llm(PROMPT.format(jd=jd, platforms=", ".join(PLATFORMS)))
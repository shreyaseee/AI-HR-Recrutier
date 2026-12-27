# AI HR Recruiter Agent

An AI agent that helps recruiters screen resumes faster and publish job postings, built for the SuperKreatives Buildathon.

**Live demo:** https://68snnn9cdy7mgyrbajsxzt.streamlit.app/
**Demo video:** ADD_VIDEO_LINK_HERE

## The problem

A single opening can bring hundreds of resumes. Recruiters spend hours reading them to find the few worth interviewing, and then still have to justify each pick to the hiring manager and write and place the job ad.

## How a recruiter actually works, and how this tool fits

1. Receive a job description (JD)
2. Screen a pile of resumes
3. Decide who to shortlist and explain why to the hiring manager
4. Prepare interview questions
5. Publish the job posting on the right platforms

The tool follows this same flow instead of just classifying resumes.

## Features

### 1. Resume screening (core)
- Upload many resumes at once (PDF, DOCX, TXT) and paste the JD
- The agent separates **must-have** and **nice-to-have** requirements from the JD
- Each candidate gets a skills score, an experience score and an overall score
- Output per candidate: matched and missing must-haves, strengths, red flags, a 2-3 sentence reasoning a recruiter can forward, and suggested interview questions
- **Adjustable weights:** a slider lets the recruiter decide how much skills vs. experience matter; the final score is calculated in code, so the ranking stays consistent
- Files that cannot be read (for example scanned PDFs) are reported instead of silently skipped

### 2. Job posting generator
- Paste a JD and get a ready-to-publish posting (about the role, responsibilities, must-have, nice-to-have, what we offer, how to apply)
- Recommends the best platforms from a fixed list, ranked, with a one-line reason for this specific role
- Includes a short social post and a downloadable text version
- Does not invent salary, location or perks that are not in the JD

## Responsible hiring

- Candidates are labelled by **file name**, not by name
- The prompt tells the model to ignore name, gender, age, nationality, marital status and college prestige, and to credit only skills that are clearly evidenced in the resume
- Every recommendation comes with reasoning, so a human can check it
- The agent supports the recruiter's decision. It does not replace it, and the final call stays with a person.

## Tech stack

Python, Streamlit, Google Gemini API, pdfplumber, python-docx, pandas, pydantic

## Project structure

```
app.py              Streamlit UI (two tabs)
core/
  llm.py            Gemini API wrapper (returns JSON)
  parser.py         PDF / DOCX / TXT to text
  schemas.py        Candidate evaluation model
  screener.py       Scoring, ranking, reasoning
  job_post.py       Job posting and platform advice
sample_resumes/     Six fictional resumes for testing
```

## Run it locally

```
git clone https://github.com/shreyaseee/AI-HR-Recrutier.git
cd AI-HR-Recrutier
pip install -r requirements.txt
```

Create a `.env` file (see `.env.example`) with your Gemini API key:

```
API_KEY=your_gemini_api_key_here
```

Then start the app:

```
streamlit run app.py
```

## Try it

1. Open the **Resume Screening** tab
2. Paste any job description, for example a Python Developer Intern role
3. Upload the files from `sample_resumes/`
4. Click **Find best candidates** and open each candidate to see the reasoning
5. Switch to **Job Posting** to generate a posting from the same JD

## Known limitations

- Scanned (image-only) PDFs have no text to read; the app flags them. OCR is a possible next step.
- Scores are produced by an AI model and can vary slightly between runs.
- The free API tier has rate limits, so very large batches can be slow.

## Future work

- OCR for scanned resumes
- Export the shortlist to CSV or Excel
- Side-by-side comparison of the top candidates
- Direct posting to job platforms
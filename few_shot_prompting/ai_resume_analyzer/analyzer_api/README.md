# AI Resume Analyzer API

## 1. Project Overview

The AI Resume Analyzer API compares a candidate's resume with a job description using the OpenAI API.

It accepts a resume as a TXT file or plain text and returns structured JSON output.

The output includes a matching score, matched skills, missing skills, and reasoning.

## 2. Project Objectives

- Build a Resume Analyzer API using FastAPI.
- Upload and validate resume files.
- Compare resumes with job descriptions.
- Generate structured JSON responses using an AI model.
- Handle API errors and timeouts.
- Add automated tests and evaluate the application.
- Document the project and prepare a demo.

## 3. Features Implemented

### Task 1 – Resume Analyzer API

- Created a FastAPI application.
- Added resume file upload and text input options.
- Added job description input.
- Integrated OpenAI API using `gpt-4o-mini`.
- Configured JSON response format.
- Extracted candidate name.
- Generated matching score between 0 and 100.
- Identified matched and missing skills.
- Generated analysis reasoning.
- Added token usage information.
- Added estimated API cost calculation.
- Created a health check endpoint.

### Task 2 – Error Handling and Timeouts

- Added a 20-second API timeout.
- Added retry handling for timeout and rate limit errors.
- Added retry handling for invalid JSON responses.
- Added appropriate HTTP status codes.
- Added a maximum file size limit of 2 MB.
- Added a maximum resume token limit of 4000 tokens.
- Added request ID logging.
- Added empty resume validation.

### Task 3 – README and Demo

- Updated the project README with purpose and architecture.
- Added project setup and installation instructions.
- Added `.env.example` for environment configuration.
- Added application run steps.
- Added example curl request.
- Documented project limitations.
- Added a fairness note explaining the importance of human review.
- Prepared a 5-minute demo plan.
- Prepared answers for AI accuracy and bias-related questions.

### Task 4 – Tests and Evaluation

- Installed pytest, httpx, and pytest-cov.
- Created automated tests using FastAPI TestClient.
- Mocked the OpenAI API responses during testing.
- Tested successful API analysis.
- Tested invalid JSON response and retry handling.
- Tested empty resume file validation.
- Tested incorrect file type validation.
- Fixed the empty resume validation issue.
- Created a golden dataset containing 8 sample resumes with expected skills.
- Created an evaluation script to calculate precision, recall, average score, and score difference between two runs.
- Executed automated tests successfully.

**Test Results:**

| Test | Result |
|---|---|
| Successful analysis | Passed |
| Invalid JSON retry | Passed |
| Empty file validation | Passed |
| Wrong file type | Passed |

- Total tests: 4
- Passed: 4
- Failed: 0
- Code coverage: 75%

**Evaluation Status:**

The actual LLM evaluation is pending due to an OpenAI API 429 error. Precision, recall, and score consistency results have not yet been verified.

Prompt improvement comparison is also pending.

## 4. Project Architecture

The application follows this workflow:

```text
User
  |
  v
Resume and Job Description
  |
  v
FastAPI Application
  |
  v
Input Validation
  |
  v
Resume Token Check
  |
  v
OpenAI API (gpt-4o-mini)
  |
  v
JSON Response Processing
  |
  v
Token Usage and Cost Calculation
  |
  v
Structured JSON Output
```

### Technologies Used

- Python
- FastAPI
- OpenAI API
- GPT-4o-mini
- Uvicorn
- Python-dotenv
- Tiktoken
- Pytest
- HTTPX
- Pytest-cov

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks API status |
| POST | `/analyze` | Analyzes a resume |

Swagger documentation:

`http://127.0.0.1:8002/docs`

## 6. Project Setup

### Step 1: Clone the repository

```bash
git clone <repository-url>
```

### Step 2: Navigate to the API folder

```bash
cd few_shot_prompting/ai_resume_analyzer/analyzer_api
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure environment variables

Create a `.env` file using `.env.example`.

Add the OpenAI API key and cost settings.

Example:

```env
OPENAI_API_KEY=your_openai_api_key_here
INPUT_COST_PER_1M=0.15
OUTPUT_COST_PER_1M=0.60
```

Never share or commit the actual `.env` file.

## 7. Run the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload --port 8002
```

Open Swagger documentation:

`http://127.0.0.1:8002/docs`

Check API health:

```bash
curl.exe http://127.0.0.1:8002/health
```

Expected response:

```json
{
  "status": "healthy"
}
```

## 8. Example API Request

The following example uploads a resume TXT file and provides a job description.

```bash
curl.exe -X POST "http://127.0.0.1:8002/analyze" -F "job_description=Python Developer with Python, SQL and FastAPI skills" -F "resume_file=@resume.txt"
```

The API returns structured JSON containing:

- candidate_name
- score
- matched_skills
- missing_skills
- reasoning
- token_usage
- estimated_cost_usd

The score is generated by the AI model and represents an estimated resume-to-job-description match.

## 9. Error Handling

| Error Case | Status Code |
|---|---:|
| Empty job description | 400 |
| Missing resume | 400 |
| Empty resume | 400 |
| Invalid file type | 415 |
| File larger than 2 MB | 413 |
| Resume over 4000 tokens | 413 |
| AI service unavailable | 503 |
| Invalid JSON response | 502 |

## 10. Testing

Run automated tests:

```bash
python -m pytest tests/test_main.py -v
```

Run tests with code coverage:

```bash
python -m pytest --cov=main --cov-report=term-missing
```

Current test results:

- 4 tests passed.
- Code coverage: 75%.
- OpenAI API calls are mocked in the automated tests.

## 11. Limitations

- The analysis depends on the OpenAI API.
- Results may vary between requests.
- The matching score is an AI-generated estimate, not an objective measurement.
- The AI may miss relevant skills or identify incorrect information.
- The reasoning may not always be accurate.
- Only TXT resume files are supported for file uploads.
- Resume files are limited to 2 MB.
- Resume text is limited to 4000 tokens.
- API usage may involve costs and rate limits.
- The system does not guarantee employment suitability.

## 12. Fairness Note

The AI Resume Analyzer is designed to support resume screening, not to make final hiring decisions.

AI-generated scores and recommendations may contain errors or bias.

The system does not guarantee unbiased results. Human review is required before making any recruitment decision.

Recruiters should evaluate candidates based on relevant skills, qualifications, and experience rather than relying only on AI-generated scores.

## 13. Task 3 – Demo Plan

The 5-minute project demo covers the following steps:

1. Start the FastAPI application.
2. Open Swagger documentation.
3. Upload a sample resume.
4. Enter a job description.
5. Show the structured JSON response.
6. Explain the matching score and reasoning.
7. Demonstrate one failure case, such as an invalid file type or oversized resume.

### Trainer Questions

**Q1. Can it be wrong?**

Yes. The AI model can make mistakes, miss skills, or generate incorrect scores and reasoning. The results should be reviewed by a human before making hiring decisions.

**Q2. How do you stop bias?**

Bias cannot be completely eliminated. We can reduce it by using job-related criteria, testing with different resumes, avoiding unnecessary personal information, and keeping human review in the decision-making process.

## 14. Conclusion

The AI Resume Analyzer API provides an automated way to compare resumes with job descriptions.

It includes resume validation, AI-based analysis, structured JSON output, error handling, timeout management, automated testing, and basic code coverage reporting.

The application can support recruiters during initial resume screening, but human review remains important for fair and responsible decisions.

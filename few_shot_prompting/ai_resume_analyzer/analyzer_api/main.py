

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from dotenv import load_dotenv
from openai import OpenAI, APITimeoutError, RateLimitError
import os
import json
import logging
import uuid
import tiktoken
import asyncio



load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

app = FastAPI(title="Resume Analyzer API")

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    timeout=20.0,
    max_retries=0
)

encoding = tiktoken.encoding_for_model("gpt-4o-mini")

MAX_RESUME_TOKENS = 4000



@app.get("/health")
def health_check():
    return {"status": "healthy"}



@app.post("/analyze")
async def analyze_resume(
    job_description: str = Form(""),
    resume_file: UploadFile = File(None),
    resume_text: str = Form(None)
):
    request_id = str(uuid.uuid4())

    logger.info("Request started: %s", request_id)

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description is required"
        )

    if resume_file is not None:
        if not resume_file.filename.lower().endswith(".txt"):
            raise HTTPException(
                status_code=415,
                detail="Only TXT files are allowed"
            )

        if resume_file.content_type not in [
            "text/plain",
            "application/octet-stream"
        ]:
            raise HTTPException(
                status_code=415,
                detail="Invalid file type"
            )

        file_content = await resume_file.read(
            2 * 1024 * 1024 + 1
        )

        if len(file_content) > 2 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="File size must be less than 2 MB"
            )
        try:
            resume = file_content.decode("utf-8")
        except UnicodeDecodeError:
            raise HTTPException(
                status_code=400,
                detail="Resume file must use UTF-8 encoding"
            )

    elif resume_text and resume_text.strip():
        resume = resume_text

    else:
        raise HTTPException(
            status_code=400,
            detail="Please upload a resume or provide resume text"
        )

    if not resume.strip():
        raise HTTPException(
            status_code=400,
            detail="Resume cannot be empty"
        )

    resume_tokens = len(encoding.encode(resume))

    logger.info(
        "Resume tokens: %s, Request ID: %s",
        resume_tokens,
        request_id
    )

    if resume_tokens > MAX_RESUME_TOKENS:
        raise HTTPException(
            status_code=413,
            detail="Resume is too long. Maximum allowed is 4000 tokens."
        )

    prompt = f"""
    Compare the resume with the job description.

    Resume:
    {resume}

    Job Description:
    {job_description}

    Return JSON with these fields:
    candidate_name, score, matched_skills,
    missing_skills, reasoning.

    Score must be between 0 and 100.
    Return only valid JSON.
    """

    for attempt in range(2):
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                response_format={"type": "json_object"}
            )

            result = json.loads(
                response.choices[0].message.content
            )

            input_tokens = response.usage.prompt_tokens
            output_tokens = response.usage.completion_tokens

            input_rate = float(
                os.getenv("INPUT_COST_PER_1M", "0.15")
            )

            output_rate = float(
                os.getenv("OUTPUT_COST_PER_1M", "0.60")
            )

            estimated_cost = (
                input_tokens * input_rate +
                output_tokens * output_rate
            ) / 1000000

            result["token_usage"] = {
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "total_tokens": response.usage.total_tokens
            }

            result["estimated_cost_usd"] = round(
                estimated_cost, 8
            )

            logger.info(
                "Request completed: %s",
                request_id
            )

            return result

        except (APITimeoutError, RateLimitError) as e:
            logger.error(
                "LLM error: %s, Request ID: %s",
                type(e).__name__,
                request_id
            )

            if attempt == 0:
                await asyncio.sleep(2)
                continue

            raise HTTPException(
                status_code=503,
                detail="AI service is temporarily unavailable. Please try again later."
            )

        except json.JSONDecodeError:
            logger.error(
                "Invalid JSON received. Request ID: %s",
                request_id
            )

            if attempt == 0:
                await asyncio.sleep(1)
                continue

            raise HTTPException(
                status_code=502,
                detail="AI returned an invalid response. Please try again."
            )

        except Exception as e:
            logger.error(
                "Analysis error: %s, Request ID: %s",
                type(e).__name__,
                request_id
            )

            raise HTTPException(
                status_code=502,
                detail="Resume analysis failed. Please try again."
            )

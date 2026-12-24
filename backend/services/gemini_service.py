import google.generativeai as genai
import asyncio
import logging
import os
import re
import json
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(BACKEND_DIR, ".env")
load_dotenv(dotenv_path=ENV_PATH)

_configured_key = None
model = None

_STATUS_MARKER_RE = re.compile(r"/\*\s*STATUS:(?:PASSED|FAILED)\s*\*/\s*", re.IGNORECASE)


def _get_model():
    global _configured_key, model
    load_dotenv(dotenv_path=ENV_PATH, override=True)
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or "YOUR_GEMINI" in api_key or "your_gemini" in api_key:
        return None
    if api_key != _configured_key or model is None:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-flash-latest')
        _configured_key = api_key
    return model


async def evaluate_submission(task_title: str, task_description: str, submitted_content: str):
    # Strip any client-supplied status markers so scores cannot be spoofed
    sanitized_content = _STATUS_MARKER_RE.sub("", submitted_content or "").strip()

    active_model = _get_model()
    if active_model is None:
        return {
            "score": 0,
            "is_correct": False,
            "feedback": "AI Evaluation is currently unavailable. Please try again later.",
            "detailed_feedback": []
        }

    prompt = f"""
    You are an expert technical interviewer and mentor. 
    Evaluate the following submission for the task: "{task_title}".
    
    Task Description:
    {task_description}
    
    User Submission:
    {sanitized_content}
    
    Provide your evaluation in strict JSON format. The JSON object must have the following keys:
    - "score": Integer from 0 to 100.
    - "is_correct": Boolean indicating if the solution is functional and correct.
    - "feedback": A detailed string summary of the evaluation.
    - "detailed_feedback": A list of objects, each with "type" ("strength" or "improvement") and "content" (string).
    - "course_recommendations": A list of objects, each with "title" (string), "provider" (string), and "justification" (briefly explaining how it addresses their specific weakness detected in this task).

    
    JSON Response:
    """

    try:
        response = await asyncio.to_thread(active_model.generate_content, prompt)
        text = response.text
        # Cleanup potential markdown code blocks
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()

        result = json.loads(text)
        return result
    except Exception as e:
        logger.exception("Error calling Gemini API")
        error_msg = str(e)
        if "429" in error_msg or "quota" in error_msg.lower():
            return {
                "score": 0,
                "is_correct": False,
                "feedback": "AI Evaluation Quota Exceeded. Please try again later.",
                "detailed_feedback": []
            }
        if "401" in error_msg or "403" in error_msg or "api key" in error_msg.lower():
            return {
                "score": 0,
                "is_correct": False,
                "feedback": "AI Evaluation is temporarily unavailable due to a configuration issue.",
                "detailed_feedback": []
            }

        return {
            "score": 0,
            "is_correct": False,
            "feedback": "Unable to evaluate submission right now. Please try again later.",
            "detailed_feedback": []
        }

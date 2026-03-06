import os

from crewai import LLM
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


llm = LLM(
    model=os.getenv("CCC_MODEL", "openai/gpt-4o"),
    temperature=float(os.getenv("CCC_TEMPERATURE", "0.1")),
    max_retries=int(os.getenv("CCC_MAX_RETRIES", "2")),
    timeout=float(os.getenv("CCC_TIMEOUT", "60")),
)

"""Run three ChatOpenAI prompts with LangSmith tracing from environment settings."""

import os

from langchain_openai import ChatOpenAI


REQUIRED_ENV_VARS = (
    "OPENAI_API_KEY",
    "LANGSMITH_API_KEY",
    "LANGSMITH_PROJECT",
)


def main() -> None:
    missing = [name for name in REQUIRED_ENV_VARS if not os.getenv(name)]
    if missing:
        names = ", ".join(missing)
        raise SystemExit(f"Missing required environment variable(s): {names}")

    if os.getenv("LANGSMITH_TRACING", "").lower() != "true":
        raise SystemExit('Set LANGSMITH_TRACING="true" before running this app.')

    llm = ChatOpenAI(model="gpt-4o-mini")
    prompts = (
        "In one sentence, define an API for a beginner.",
        "Explain how LangChain tracing helps debug an incorrect answer in three concise bullet points.",
        "Compare a short prompt with a detailed prompt for planning a two-day Kyoto trip. Give a practical itinerary with morning, afternoon, and evening sections for both days, and briefly explain which details make the plan useful.",
    )

    for number, prompt in enumerate(prompts, start=1):
        response = llm.invoke(prompt)
        print(f"Run {number}\nPrompt: {prompt}\nAnswer: {response.content}\n")


if __name__ == "__main__":
    main()

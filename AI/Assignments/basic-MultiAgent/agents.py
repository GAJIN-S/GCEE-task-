
from config import llm
from state import ReviewState

from prompts import (
    CODE_ANALYZER_PROMPT,
    BUG_DETECTOR_PROMPT,
    SECURITY_REVIEWER_PROMPT,
    CODE_OPTIMIZER_PROMPT,
    REVIEW_GENERATOR_PROMPT
)

def get_response_text(response):
    content = response.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        return "\n".join(
            item["text"]
            for item in content
            if isinstance(item, dict) and "text" in item
        )

    return str(content)


def code_analyzer(state: ReviewState):

    prompt = CODE_ANALYZER_PROMPT.format(
        code=state["code"]
    )

    response = llm.invoke(prompt)

    print("\ CODE ANALYSIS")
    print(response.content)

    return {"analysis": get_response_text(response)}


def bug_detector(state: ReviewState):

    prompt = BUG_DETECTOR_PROMPT.format(
        code=state["code"]
    )

    response = llm.invoke(prompt)

    print("\n BUG DETECTION ")
    print(response.content)

    return {"bugs": get_response_text(response)}


def security_reviewer(state: ReviewState):

    prompt = SECURITY_REVIEWER_PROMPT.format(
        code=state["code"]
    )

    response = llm.invoke(prompt)

    print("\nSECURITY REVIEW ")
    print(response.content)

    return {"security": get_response_text(response) }


def code_optimizer(state: ReviewState):

    prompt = CODE_OPTIMIZER_PROMPT.format(
        code=state["code"]
    )

    response = llm.invoke(prompt)

    print("\nCODE OPTIMIZATION ")
    print(response.content)

    return {"optimization": get_response_text(response)}


def review_generator(state: ReviewState):

    prompt = REVIEW_GENERATOR_PROMPT.format(
        analysis=state["analysis"],
        bugs=state["bugs"],
        security=state["security"],
        optimization=state["optimization"]
    )

    response = llm.invoke(prompt)

    print("\nFINAL CODE REVIEW")
    print(response.content)

    return {"final_report": get_response_text(response)}

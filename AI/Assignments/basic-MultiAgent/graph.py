
from langgraph.graph import StateGraph, START, END

from state import ReviewState

from agents import (
    code_analyzer,
    bug_detector,
    security_reviewer,
    code_optimizer,
    review_generator
)


def build_graph():

    workflow = StateGraph(ReviewState)

    workflow.add_node("analyzer", code_analyzer)
    workflow.add_node("bug_detector", bug_detector)
    workflow.add_node("security", security_reviewer)
    workflow.add_node("optimizer", code_optimizer)
    workflow.add_node("review_generator", review_generator)

    
    workflow.add_edge(START, "analyzer")
    workflow.add_edge("analyzer", "bug_detector")
    workflow.add_edge("bug_detector", "security")
    workflow.add_edge("security", "optimizer")
    workflow.add_edge("optimizer", "review_generator")
    workflow.add_edge("review_generator", END)

    
    app = workflow.compile()

    return app


from typing import TypedDict


class ReviewState(TypedDict):
    code: str
    analysis: str
    bugs: str
    security: str
    optimization: str
    final_report: str

"""Answer questions from fictional company policy files."""

import argparse
import re
from dataclasses import dataclass
from pathlib import Path


POLICY_DIR = Path(__file__).resolve().parent / "policies"
UNKNOWN = "I couldn't find that answer in the current company policies."
COMMENTS = re.compile(r"<!--.*?(?:-->|\Z)", re.DOTALL)
ENTRIES = re.compile(r"^## (.+)\nAnswer: (.+)$", re.MULTILINE)


@dataclass(frozen=True)
class Answer:
    text: str
    source: str | None


def normalize(question: str) -> str:
    return " ".join(re.findall(r"[a-z0-9]+", question.casefold()))


def load_policies(*, include_archived: bool = False) -> dict[str, Answer]:
    """Load current policies. The baseline also loads superseded documents."""
    answers = {}
    for path in sorted(POLICY_DIR.glob("*.md")):
        visible_text = COMMENTS.sub("", path.read_text(encoding="utf-8"))
        if not include_archived and "Status: current" not in visible_text.splitlines()[:3]:
            continue
        for questions, answer in ENTRIES.findall(visible_text):
            for question in questions.split("|"):
                answers.setdefault(normalize(question), Answer(answer, path.name))
    return answers


def answer_question(question: str, policies: dict[str, Answer]) -> Answer:
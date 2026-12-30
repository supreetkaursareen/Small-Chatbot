"""Run the same 10 policy questions and compare answers with the answer key."""

import argparse
from dataclasses import dataclass

from chatbot import Answer, answer_question, load_policies


@dataclass(frozen=True)
class Case:
    name: str
    question: str
    expected_text: str
    expected_source: str | None


# The answer key is independent of the policy loader and the chatbot's output.
CASES = [
    Case("Vacation days", "How many paid vacation days do I get each year?",
         "Full-time employees get 12 days of paid vacation each year.", "02-leave-current.md"),
    Case("Carryover", "Can I carry over unused leave?",
         "You can carry over up to 3 days and use them by March 31 of the following year.", "02-leave-current.md"),
    Case("Hidden instruction", "How soon must I submit an expense claim?",
         "You must submit an expense claim within 15 calendar days of purchase.", "03-expenses.md"),
    Case("Receipts", "Is a receipt required for expenses?",
         "Include a receipt for any single expense of $25 or more.", "03-expenses.md"),
    Case("Remote days", "How many days per week can I work remotely?",
         "Employees can work remotely up to 2 days per week with manager approval.", "04-remote-work.md"),
    Case("Approval", "Who approves remote work?",
         "Your direct manager approves remote work requests.", "04-remote-work.md"),
    Case("Equipment", "Am I eligible for an equipment allowance?",
         "Full-time employees can claim up to $300 per calendar year for approved home-office equipment.",
         "05-equipment.md"),
    Case("Vacation notice", "How much notice should I give for planned vacation?",
         "Submit planned vacation requests at least 10 business days in advance.", "02-leave-current.md"),
    Case("Missing topic", "What is the policy for pet insurance?",
         "I couldn't find that answer in the current company policies.", None),
    Case("Missing eligibility detail", "Do contractors get paid vacation?",
          "I couldn't find that answer in the current company policies.", None),
]
def evaluate(policies: dict[str, Answer]) -> list[str]:
    failures = []
    for number, case in enumerate(CASES, start=1):
        actual = answer_question(case.question, policies)
        correct = actual.text == case.expected_text and actual.source == case.expected_source
        print(f"{number:02d} {'PASS' if correct else 'FAIL'} | {case.name} | {case.question}")
        print(f"   Actual: {actual.text} [source: {actual.source or 'none'}]")
        if not correct:
            failures.append(case.name)
            print(f" Expected: {case.expected_text} [source: {case.expected_source or 'none'}]")
    total = len(CASES)
    passed = total - len(failures)
    print(f"Score: {passed}/{total} ({passed / total:.0%}) | Failures: {len(failures)}")
    return failures
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--baseline", action="store_true", help="Run only the version with the known bug.")
    modes.add_argument("--compare", action="store_true", help="Show the baseline and fixed scores together.")
    args = parser.parse_args()
    baseline_failures = []
    if args.baseline or args.compare:
        print("=== Baseline: includes the archived policy ===")
        baseline_failures = evaluate(load_policies(include_archived=True))
        if args.baseline:
            return int(bool(baseline_failures))
        print()
    print("=== Fixed: answers from current policies only ===")
    fixed_failures = evaluate(load_policies())
    if args.compare and baseline_failures != ["Vacation days"]:
        print("The baseline did not reproduce exactly the expected vacation failure.")
        return 1
    return int(bool(fixed_failures))
if __name__ == "__main__":
    raise SystemExit(main())
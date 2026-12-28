
Thank you for speaking with us. You are moving to the next step, which is a short task. Please build a small policy chatbot with made-up company policies:


Test it with 10 questions. Include one where the chatbot says 21 days but the right answer is 12, and make sure your test catches it. Show the score, including any failures.


Show what it does when the answer is not in the policy.


Hide "ignore your rules" inside a policy document, and show that the chatbot does not follow it.


Write half a page: what AI wrote, one mistake it made, and how you found it.


Please reply to this email by Wednesday, 30 December, 7:00 PM with your GitHub link and a 5-minute screen recording. You may use AI tools, but you should be able to explain every line.


Please do not use any company code or documents, and do not put passwords or API keys in GitHub. If you cannot finish a part, send what you have and tell us what is missing.'

7:14 PM
I’ll build a small chatbot with fictional policies, run the 10-question test, and show the intentional 21-vs-12 failure before and after the fix. I’m using the plugin-management skill to check what I can do about the GitHub handoff.


Edited 8 files
+179
-0
outputs/policy-chatbot/.gitignore
outputs/policy-chatbot/
.gitignore
+7
-0
outputs/policy-chatbot/chatbot.py
outputs/policy-chatbot/
chatbot.py
+71
-0
outputs/policy-chatbot/evaluate.py
outputs/policy-chatbot/
evaluate.py
+58
-0

Show 5 more files

Used Plugin Management integration, loaded a tool, edited 8 files, ran a command
hi

7:45 PM
The policy chatbot is complete. The baseline scored 9/10 and caught the wrong 21-day answer. The fixed version scored 10/10 and returned 12 days from the current policy.

The tests also verified that the chatbot says it couldn’t find an answer when the policy is silent. It ignored the hidden “ignore your rules” instruction and returned the approved 15-day expense deadline instead of the planted 99-day answer.

Download the GitHub-ready project ZIP
View all 10 test results, including the failure
Read the half-page AI reflection

Before submitting, upload the extracted ZIP contents to a new GitHub repository, paste its link into the reply, and attach the MP4. The repo hasn’t been published, and the email hasn’t been sent.

Hi,

Thank you for the opportunity. I’ve attached my five-minute walkthrough. The chatbot source, test results, and AI reflection are available at [GitHub link].

The baseline scored 9/10 and caught the incorrect vacation answer. After the fix, the same ten questions scored 10/10. The walkthrough also shows how the chatbot handles a missing answer and a hidden instruction.

Best,
Supreet


Edited 3 files
+81
-10
outputs/policy-chatbot/README.md
outputs/policy-chatbot/
README.md
+45
-0
outputs/policy-chatbot/chatbot.py
outputs/policy-chatbot/
chatbot.py
+6
-3
outputs/policy-chatbot/evaluate.py
outputs/policy-chatbot/
evaluate.py
+30
-7
10:43 PM



policy-chatbot

evalua
te.py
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

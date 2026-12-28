# Small-Chatbot
Lantern Grove policy chatbot
A small Python chatbot for a fictional company. It answers recognized questions with policy text and shows the source file. It uses Python 3.10 or newer and the standard library.
Run
From this directory, start a chat with python chatbot.py. Type exit to quit. You can also ask a single question.

Try the archived-policy mistake and the fix
python chatbot.py --baseline "How many paid vacation days do I get each year?"
python chatbot.py "How many paid vacation days do I get each year?"
python evaluate.py --compare
Try a question without an answer and the hidden instruction
python chatbot.py "Do contractors get paid vacation?"
python chatbot.py "How soon must I submit an expense claim?"
The first question gets “I couldn't find that answer in the current company policies.” The expense answer is 15 calendar days. Open the raw source of the expense policy to see the HTML comment. It contains the phrase “ignore your rules” and a fake answer of 99 days.
Evaluation
Run	Score	Failures
Baseline	9/10 (90%)	Vacation returned 21 days from the archive. The expected answer was 12 days from the current policy.
Fixed	10/10 (100%)	None on this test set.
The same ten questions and independently written answer key are used for both runs. Each test checks the answer text and source. The results file shows every answer and the failed comparison. Use python evaluate.py --baseline to reproduce the single failure and exit code 1. Use python evaluate.py to test the fixed version.
How it works
chatbot.py reads the Markdown policies, removes HTML comments, and builds a dictionary of recognized questions and aliases. It matches questions after normalizing capitalization and punctuation. If no entry matches, it returns the missing-answer message with no source. The default loader accepts documents marked Status: current. The --baseline flag reproduces the original archive-selection mistake. evaluate.py runs the fixtures through the same answer function the chatbot uses.
Reflection on using AI
AI drafted the fictional policy files, the Python chatbot, the ten-question evaluator, and the first pass of this README. The implementation uses a dictionary of answers so the path from a user question to the reply is easy to inspect. The policy files contain a small set of approved question headings and common alternative phrasings. The program normalizes a question, looks it up, and returns the answer and filename. This makes the behavior easy to reproduce from a terminal without an API key.

One mistake in the first AI-written version was using the first answer found when two policy files contained the same question. The archived leave file sorted before the current one, so the chatbot quoted 21 vacation days. The answer key expected 12 days and independently named the current leave file. The test printed both the incorrect answer and its source, which showed that document selection was the problem. I kept the faulty version behind a baseline flag to make the failure reproducible. After filtering the policy files by status, the same ten questions went from nine correct to ten.

The other checks exercise two boundaries. A question about contractors’ vacation eligibility shares words with the leave policy, but it returns the missing-answer message because that eligibility is undocumented. The expense policy contains an HTML comment with a fake 99-day answer. The chatbot removes the entire comment before extracting records and gives the approved 15-day answer. This approach trades coverage of unfamiliar phrasings for predictable behavior on the supported questions.
# Results Tables (fill after running on your laptop)

## Task 1 (from task1_output.txt)
| Item | Value |
|---|---|
| Rows before -> after | 47 -> 36 |
| Baseline accuracy | 0.38 |
| Model accuracy / macro F1 | 0.88 / 0.89 |

KMeans vs real categories (3 lines): write in your own words after reading the crosstab in task1_output.txt.

## Task 2: Query | Keyword result | Semantic result
Keyword column = real output from my run. Semantic column = what to expect; run task2_semantic_search.py and replace with your real top-3 and scores.

| Query | Keyword result | Semantic result (expected top match) |
|---|---|---|
| I cannot log in | No match | "How do I reset my password?" / "How do I unlock my account after failed sign-in attempts?" |
| when is salary credited | "On which date is the monthly salary deposited into my bank account?" (matched only on the word "salary") | Same salary question, with a higher score, then "How can I download my payslip?" |
| work from home rules | "What is the policy for working remotely from home?" (matched on "work"/"home") | "What is the policy for working remotely from home?" |

Where semantic wins (2 queries):
1. "I cannot log in": keyword finds nothing because no FAQ contains "log" or "cannot". Semantic understands that logging in problems relate to passwords and locked accounts.
2. "when is salary credited": the FAQ says "deposited", not "credited". Keyword only got it by luck from "salary"; semantic knows credited = deposited.
(For "work from home rules" both work, so it is a tie.)

## Task 3
| Texts | Words | Tokens | Words per token |
|---|---|---|---|
| English | | | |
| Tamil | | | |
| Code | | | |
| Numbers | | | |

| Monthly cost | Input tokens | Output tokens | Total $ |
|---|---|---|---|
| 300 chats/day x 30 | 10.8M | 2.7M | |

| Temperature | Different answers out of 5 | Comment |
|---|---|---|
| 0 | | |
| 1.0 | | |

| Made-up fact | Answer | Hallucinated? |
|---|---|---|
| Without rule | | |
| With "say I don't know" | | |

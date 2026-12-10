# Task 4 - Decision Table and Proposal

## Which tool for which problem?

| Problem | Input | Output | Speed / cost / explainability | Tool | Human check? | Don't use AI? |
|---|---|---|---|---|---|---|
| GST on invoices | Numbers (amount, tax rate) | Exact amount | Instant, free, must be explainable | Normal code (formula) | Only when tax rules change | **Yes.** AI can get maths wrong |
| Leave balance of an employee | Employee ID | One number | Instant, free, must be correct | Database query | Only for disputes | **Yes.** AI could make up a number |
| Ranking resumes | Resume text + job description | Ranked list | Can be slow, low cost, need reasons | Embeddings (similarity) | **Yes.** Recruiter decides | Don't auto-reject anyone |
| Questions on a 60-page contract | Long PDF + question | Answer with the clause | A few seconds, medium cost, must show source | RAG (search + LLM) | **Yes.** Legal checks important answers | Not for final legal advice |
| Next month's sales | Past sales numbers | A number | Batch, low cost, explain trend | Normal forecasting (moving average, Prophet) | Manager checks it | LLM is a poor fit |

Simple rule: exact maths = code, lookup = database, messy text = AI, numbers over time = classic ML.

---

# Proposal: Contract Q&A Assistant

**Problem:** People spend 20-40 minutes searching 60-page contracts for simple answers like "What is the notice period?"

**Approach (RAG):**
1. Read the PDF and cut it into small pieces (about 500 tokens each), remembering page numbers.
2. Turn each piece into an embedding and store it.
3. When someone asks a question, find the 5 most similar pieces.
4. Give those pieces to an LLM and tell it: "Answer only from this text, name the clause, and say 'not found' if it isn't there." Temperature 0.
5. Show the answer with the original text next to it.

**Data needed:** 20-30 sample contracts (text PDFs), permission to use them, and 50 real questions with correct answers checked by the legal team.

**How we measure success:**
- 90% or more of answers correct on the 50 questions
- Right clause found in top 5 results at least 95% of the time
- Made-up answers 2% or less
- Answer in under 8 seconds

**Build time:** about 4 weeks (ingestion, search, testing, simple UI and pilot).

**Trade-offs:**
- More text sent to the LLM = better answers but higher cost and slower
- Small pieces are precise but lose context; big pieces are noisy
- A cloud LLM is easy but contracts are confidential; a private setup is safer but more work
- Scanned pages and tables are harder to read
- A person still has to check important answers

## "Why not just ask ChatGPT?"
- **Privacy:** Contracts are confidential, and we shouldn't paste them into a public tool.
- **Trust:** ChatGPT can invent clauses. Our tool shows the exact source, so anyone can check it in seconds.
- **Scale:** It works on all our contracts, keeps a log, and we can measure its accuracy.
- **Cost:** Pasting a whole contract every time is expensive and details get missed. Searching first is cheaper and sharper.

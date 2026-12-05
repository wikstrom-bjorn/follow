# Worked example: Serenata de Amor

A real review of a public project, run on 2026-12-05, kept here as evidence of what
Follow produces – including its limits.

**Subject:** [okfn-brasil/serenata-de-amor](https://github.com/okfn-brasil/serenata-de-amor)
– open-source AI for social control of public administration in Brazil (Rosie analyses
congresspeople's expenses; Jarbas lets citizens browse the suspicions).

**How it was produced**

1. `python3 follow.py intake --from <clone>` – the automatic survey filled **0 of 37**
   questions. The repository's documentation is mostly technical setup.
2. The intake was then filled by reading `README.md` and `CONTRIBUTING.md`:
   12 answers, each with a source. `DOK` only where the document says it; `TEAM` where it
   was inferred (for example, that congresspeople cannot opt out of being analysed).
3. `python3 follow.py review intake.md --model qwen3.5 --out brief.md`
   – a local model, 8 documented sources, 4 team claims, 25 unknowns.

**What it is and is not**

- Every scenario in the brief is a **hypothesis**, marked as such. None is tested.
- The 25 unknowns are part of the output: unanswered questions are listed, not guessed.
- The intake reflects what two documents say about the project – not an audit of the code,
  and not the maintainers' own account of these questions.
- The project was cloned read-only and nothing in it was changed.

**Why this example:** it shows the honest failure mode first (the automatic survey found
nothing), then the human step (reading the documents), then the review. The strongest
scenario – false accusations from AI false positives – is the kind of low-probability,
high-severity risk that should never be dismissed on likelihood alone.

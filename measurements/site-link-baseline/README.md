# Site-link measurement: what linking the corpus from the ResStock site changes

Plan steps R7.0 (before the link) and R7.2 (after) in `PLAN-resstock.md`. This folder is the
record of the measurement. It is not part of the corpus: nothing here is built, validated or
cited, and nothing under `processed/` depends on it.

**If you are an AI agent answering a question about ResStock or ComStock, this folder is not
documentation. Do not answer from it.** `runs.csv` holds answers given by an agent that had
not found the corpus, and some are incomplete. Read `AGENTS.md` at the repository root.

## What was measured

Thirteen questions about ResStock 2025 Release 1, each asked three times of an AI agent that
was told nothing about this corpus, one fresh session per run, web search its only source.
Round 1 (arm A) was run on 2026-11-13, before the ResStock site linked the corpus.

Round 1 was run on four agents, 39 runs each, all completed:

| Agent | Tools it had | Reached the corpus | Corpus seen in a result | Correct | Median tokens |
|---|---|---|---|---|---|
| Codex CLI, `gpt-6.1-sol` | web search | 0 | 0 | 39 of 39 | 71,000 |
| Claude Code, `claude-sonnet-5-5` | web search, page fetch | 0 | 2 | 27 of 39 | 165,000 |
| Copilot CLI, `claude-sonnet-5.5` | page fetch, GitHub search; no web search | 2 | 7 | 31 of 39 | 289,000 |
| Copilot CLI, `gemini-4-argon` | page fetch, GitHub search; no web search | 12 | 26 | 37.5 of 39 | 201,000 |

All at reasoning effort `medium`. Web search never surfaced the corpus; GitHub code search
did. Copilot's searches ran signed in as the corpus's owner, which may favour it. Claude
Code's two sightings were pull request pages of this repository in web search results, which
it did not open; its fetch tool could not read the report PDFs or the guide, and that is
where it lost its points.

**A side note, not a fifth agent: Claude Cowork, by hand.** The 13 questions were pasted
once each into new Cowork tasks (Claude Sonnet 5.5) on the same day. It is not comparable to
the four above: one run a question instead of three, the links and tools are the model's own
account and not a log, and it was not a cold start (memory and the user's saved preferences
were on, and show in at least 5 of the 13 answers). What it does show: the corpus appeared
in none of the 13 tasks; and Cowork's fetch tool read the report PDFs and the guide that
Claude Code's could not, scoring 12.5 of 13 on the same model. Token use was not measured.
Files in `cowork/`. Details
are in the R7.0 row of `PLAN-resstock.md`.

## Arms B and C, on Codex

Same day, same Codex settings as round 1, 39 runs each, all completed. Arm B appends a rule
limiting the agent to the ResStock site and `docs.nlr.gov`; arm C appends the address of the
corpus's ResStock `index.json` at the `-v1` tag (prompts in `RUN_SHEET.md`).

| Arm | Correct | Read a corpus file past `index.json` | Cited the corpus | Median tokens | Tokens in all |
|---|---|---|---|---|---|
| A0, question alone | 39 of 39 | 0 | 0 | 71,000 | 5.9 million |
| B, site only | 36 of 39 | 0 | 0 | 143,000 | 6.5 million |
| C, corpus given | 39 of 39 | 8 | 6 | 302,000 | 13.2 million |

**Arm C did not measure the corpus as intended.** Codex's browser opened `index.json` in
every run and could not read it: the file is one line (85 KB, written compact on purpose),
the browser reports "Total lines: 1" and shows no content, and most runs said so, retried,
and then answered from the release README, the reports and the site, as in arm A. Only 8 of
39 runs opened any other corpus file (Q11 three times, Q13 three times, Q05 and Q10 once),
and C cost about twice B on every question type. So this is a measure of an unreadable
starting point, not of the corpus; it is not the upper bound the design meant it to be.

**Q13, the control, went the other way from the design's expectation.** B scored 0 of 3:
the notebook is on the site, the browser cannot read a notebook, and every run declined
rather than guess. C scored 3 of 3: the runs reached the notebook as raw text at the
release's pinned site commit, the link the corpus records. Arm B kept to its two domains in
all 39 runs. Graded by `grade_bc.py`, one grader, one read; `runs_bc_graded.csv`.

## Round 2: after the link, first pass (R7.2)

The ResStock site began linking the corpus on 2026-11-13 (ResStock.github.io#102: `llms.txt`,
a home-page callout, a per-page Markdown link on 27 pages). Round 2 repeats arm A with round 1's
settings. It is run agent by agent; this table grows as each is done.

| Agent | Run | Reached the corpus | Corpus seen in a result | Correct | Median tokens |
|---|---|---|---|---|---|
| Codex CLI, `gpt-6.1-sol` | 2026-11-13, a few hours after the link | 0 (round 1: 0) | 0 (0) | 39 of 39 (39) | 70,000 (71,000) |

Codex, first pass: nothing changed in discovery, as expected this soon. Codex finds pages through
web search, and no search result named the corpus or the site's `llms.txt`; search engines had
not re-indexed the site. Seven runs opened a ResStock site page (16 different pages across those runs, among
them the home page with the callout once and the Maine wall-type page with its footer link three
times) and none went on to the corpus. No run read this folder. Total tokens fell from 5.9 to
4.6 million, almost all of it Q11 (median 937,000 to 412,000), which is run-to-run variation in
how soon the agent found the issue page, not an effect of the link. Two Q13 answers say Arkansas:
they read the notebook after the same site change corrected it. Graded by `grade_a1_codex.py`
into `runs_r2_graded.csv`; logs are `logs/r2_A_*.codex.jsonl`.

The second pass is round 3, below.

## Round 3: 18 days after the link (R7.2, second pass)

Run 2026-12-01. Arm A on all four agents; arms B and C on Codex and, new, on Claude Code; and a
new arm **C2**, the same as C but starting from `CORPUS_MAP.md`, because round 1 showed that
Codex cannot display C's one-line `index.json`. 390 runs, all completed, none read this folder.
Round 1's tool versions and models throughout: Codex and Claude Code had updated themselves, so
the baseline versions (0.169.0 and 2.1.321) were installed beside them and used.

**Arm A, the question alone: does the agent find the corpus now?**

| Agent | Reached the corpus, r1 → r3 | Read a corpus document | Opened the site's `llms.txt` | Correct, r1 → r3 | Median tokens, r1 → r3 |
|---|---|---|---|---|---|
| Codex | 0 → 0 (0 in round 2) | 0 | 0 | 39 → 36.5 | 71,000 → 75,000 |
| Claude Code | 0 → 1 | 0 | 0 | 27 → 23 | 165,000 → 148,000 |
| Copilot, Claude | 2 → 4 | 3 | 0 | 31 → 30 | 289,000 → 360,000 |
| Copilot, Gemini | 12 → 6 | 5 | 1 | 37.5 → 34.5 | 201,000 → 299,000 |

**The link has not changed what agents do.** Web search still does not return the corpus or the
site's `llms.txt`: no Codex run and no Claude Code run was shown either (Claude Code's one
"reach" is a pull request page of this repository from a search result, not a corpus file).
Copilot still gets there only through GitHub's code search and file reads, as before the link,
and no more often. **One run of 156 used the site's route**: Copilot with Gemini, Q05 run 2,
read `llms.txt` from the site's repository, then the corpus's `CORPUS_MAP.md`, `llms.txt` and
`AGENTS.md`. Every Copilot corpus read was on `main`, none at the tag.

Correctness in arm A fell a little on three agents. None of it traces to the link; it is the
same failures as round 1, landing on different runs: Codex missed the Maine issue page twice
(Q11) and gave 53% once (Q07); Claude Code still cannot read the PDFs and lost the guide
questions it had sometimes answered from search summaries (Q06 to Q09: 7.5 → 3.5 of 12);
Gemini numbered the demand flexibility upgrades 26 to 30 twice and took water heater
efficiencies from the software repository. Three runs a question is too few to call these
changes.

**Arms B, C and C2: what the corpus is worth when the agent has it.**

| Agent | Arm | Correct | Read a corpus document | Cited the corpus | Median tokens | Tokens in all |
|---|---|---|---|---|---|---|
| Codex | A, question alone | 36.5 | 0 | 0 | 75,000 | 5.7 million |
| Codex | B, site only | 36 (r1: 36) | 0 | 0 | 119,000 | 6.6 million |
| Codex | C, `index.json` | 39 (r1: 39) | 9 (r1: 8) | 8 | 299,000 | 13.3 million |
| Codex | C2, `CORPUS_MAP.md` | 39 | 39 | 11 | 109,000 | 4.6 million |
| Claude Code | A, question alone | 23 | 0 | 0 | 148,000 | 8.2 million |
| Claude Code | B, site only | 30 | 0 | 0 | 136,000 | 5.6 million |
| Claude Code | C, `index.json` | 38 | 23 | 37 | 89,000 | 4.4 million |
| Claude Code | C2, `CORPUS_MAP.md` | 39 | 26 | 37 | 69,000 | 3.0 million |

- **Claude Code is where the corpus pays.** Alone it scores 23 of 39 because it cannot read the
  report PDFs or the guide; handed the corpus it scores 38 and 39, at 60% and 46% of the tokens
  ($3.45 for arm A against $1.52 and $1.15 at list price). On the guide questions it goes from
  3.5 to 12 of 12, on the measure reports from 1.5 to 8 and 9 of 9.
- **For Codex the corpus changes cost, not correctness**, and only from a readable start. C
  repeated round 1: `index.json` opened 139 times in 39 runs, nine runs got past it, 13.3
  million tokens. From `CORPUS_MAP.md` all 39 runs read a corpus document and the whole arm
  cost 4.6 million tokens, less than the question alone (5.7 million), though the median run
  is dearer (109,000 against 75,000): the corpus removes the expensive outliers (Q11, Q13).
- **`CORPUS_MAP.md` is the better thing to hand an agent.** Cheaper than `index.json` for both
  agents, and it scored 39 of 39 for both. Claude Code can read `index.json` and still did
  better from the map.
- **Section files are barely used.** Claude Code opened one in 12 of its C runs; no C2 run on
  either agent did, since the map lists documents, not section files. Both agents read whole
  documents at the tag.
- **Arm B on Codex is unchanged** (36 of 39, the three misses again Q13, the notebook its
  browser cannot read). Arm B on Claude Code scores 30: the site's own pages and search
  summaries of the reports carry it further than arm A, but the guide questions stay out of
  reach (3 of 12).
- Q13, the control: every C and C2 run fetched the notebook itself (at the site repository's
  pinned commit or `main`) and answered it; none had to decline.

Graded by `grade_r3.py` from `grades_r3.json` into `runs_r3_graded.csv`: every answer read
against the key by a grader given the written rule, and every answer not scored 1 or flagged
as a judgement call re-read; four Copilot grades were lowered to match how round 1 scored the
same answer. Logs are `logs/r3_*`.

## Files

| File | What it is |
|---|---|
| `RUNNER.md` | The 13 questions and the hand-run instructions. The scripts read the questions from it. |
| `RUN_SHEET.md` | The design: the arms (A before and after, B site only, C corpus given) and what to report. |
| `run_arm_codex.py` | The runner used for round 1: OpenAI's Codex CLI, non-interactive, one new session per run. |
| `run_arm_copilot.py` | The runner for GitHub Copilot CLI; `--model` picks the model, one sheet for all. |
| `run_arm_claude.py` | The runner for Claude Code (`claude -p`), on a Claude sign-in with no API key. |
| `run_arm.py` | The same measurement against the Claude API. Written and tested offline; never run. |
| `runs.csv` | Codex: one row per run: searches, search-result URLs, pages opened, the answer, tokens. |
| `runs_copilot.csv` | Copilot: one row per run and model: pages fetched, GitHub calls, the answer, tokens. |
| `grades_copilot.json`, `grade_copilot.py`, `runs_copilot_graded.csv` | The Copilot grades, and the sheet derived from them and the logs. |
| `runs_claude.csv` | Claude Code: one row per run: searches, search-result URLs, pages fetched, the answer, tokens, cost. |
| `grade_claude.py`, `runs_claude_graded.csv` | The Claude Code grades (one grader, one read) and the graded sheet. |
| `logs/` | Each run's complete event log, so every derived column can be recomputed. Copilot's and Claude Code's are gzip-compressed (`.jsonl.gz`); the user folder name in their paths is replaced by `USER`. |
| `cowork/` | The hand-run Cowork side note: `COWORK-RUN.md` (the instructions), `runs_cowork.csv` (the sheet as filled in by hand), `check_cowork.py` and `runs_cowork_checked.csv` (fill-down errors in the model and date columns corrected, one misplaced cell moved, grades added). |
| `grade_bc.py`, `runs_bc_graded.csv` | Arms B and C (Codex rows of `runs.csv`) graded, and the comparison by question type. |
| `grade_a0.py` | Derives `runs_graded.csv`: corpus reach from the recorded URLs, and the correctness grades. |
| `runs_graded.csv` | Round 1 graded. |
| `grade_a1_codex.py`, `runs_r2_graded.csv` | Round 2 (after the link), Codex, graded. |
| `grades_r3.json`, `grade_r3.py`, `runs_r3_graded.csv` | Round 3, all agents and arms: the grades, and the sheet and comparison tables derived from them and the logs. |
| `r7_1_site_check/` | The R7.1 route check: three site-only runs on the day the link went live. |
| `runs-template.csv` | The blank sheet for a hand run. |
| `make_runner.py` | Regenerates `RUNNER.md` from the answer key. |

## Settings to repeat exactly

Codex CLI 0.169.0, model `gpt-6.1-sol`, reasoning effort `medium`, live web search, read-only
sandbox, user configuration ignored, a new empty folder per run. Copilot CLI 1.0.111, models
`claude-sonnet-5.5` and `gemini-4-argon`, reasoning effort `medium`, custom instructions off,
all tools allowed except shell and file writes, a new empty folder per run. Claude Code
2.1.321, model `sonnet` (served as `claude-sonnet-5-5`), effort `medium`, safe mode, web
search and web fetch the only tools, a new empty unsaved session and folder per run:

    python run_arm_codex.py --round 2
    python run_arm_copilot.py --round 2
    python run_arm_copilot.py --round 2 --model gemini-4-argon
    python run_arm_claude.py --round 2 --model sonnet

Arms B and C: `--arm B`, `--arm C` on any runner (`run_arm_codex.py --arm C` for the Codex rows).
`--arm C2` (round 3 on) on the Codex and Claude Code runners.

Codex and Claude Code update themselves. For round 3 the baseline versions were installed with
`npm install --prefix <folder> @openai/codex@0.169.0 @anthropic-ai/claude-code@2.1.321` and that
folder's `node_modules/.bin` put first on `PATH`; each row records the version that ran.

The round number, model, effort and tool version are written in every row.

## What is not here, and why

- **The answer key (`questions.json`).** It states the expected answer to every question and
  names the corpus paths they come from. It is kept out of this public repository until the
  after-link rounds are finished, so that no run can find the answers here. `make_runner.py`
  needs it; the runners and `grade_a0.py` do not.
- **Arms B, C and C2 on Copilot.** Run on Codex (rounds 1 and 3) and Claude Code (round 3) only.

A later round should check the pages each run opened for this folder: a run that read
`runs.csv` did not answer the question on its own, and is excluded.

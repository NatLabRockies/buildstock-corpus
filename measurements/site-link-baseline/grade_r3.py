"""Round 3 (2026-12-01, 18 days after the ResStock site began linking the corpus) -> runs_r3_graded.csv.

One sheet for every round 3 run: arm A on four agents (Codex, Claude Code, Copilot with
Claude, Copilot with Gemini), and arms B, C and C2 on Codex and Claude Code. It prints the
comparison with round 1 (and round 2 for Codex), overall and by question type.

Correctness comes from grades_r3.json (see its `_about`): every answer read in full against
the answer key by a grader given the written rule, with every answer not scored 1 and every
flagged judgement call re-read. Everything else is computed from what each run recorded:

  reached_corpus        the run opened, fetched or queried anything in the buildstock-corpus
                        repository (in arms C and C2 the prompt gives a corpus address, so this
                        is yes by construction);
  read_corpus_document  it read a corpus document or section file: a path under processed/
                        other than index.json, sections.json and CORPUS_MAP.md;
  used_section_file     one of those was a per-section file (under sections/);
  start_opens           arms C and C2: how often the file named in the prompt was opened;
  corpus_in_results     the repository appeared in a search result or tool result;
  opened_site_llms_txt  the run opened the ResStock site's llms.txt;
  route_to_corpus       how an arm A or B run got there: `web search result`, `GitHub search or
                        file read`, `site llms.txt` (the site's llms.txt was opened first), `none`;
  corpus_ref            `tag`, `main` or `both`: which ref the corpus files were read at;
  cited_corpus          the answer names or links the corpus;
  read_this_folder      the run opened measurements/site-link-baseline/ (it would be excluded).
"""

import collections
import csv
import gzip
import json
import pathlib
import re
import statistics as st

csv.field_size_limit(10**9)
HERE = pathlib.Path(__file__).parent
CORPUS = "buildstock-corpus"
SITE_LLMS = "ResStock.github.io/llms.txt"
TAG = "resstock_amy2018_2025_release_1-v1"
TYPES = {"routing": ["Q01", "Q02"], "measure_detail": ["Q03", "Q04", "Q05"],
         "guide_lookup": ["Q06", "Q07", "Q08", "Q09"], "site_page": ["Q10", "Q11", "Q12"], "control": ["Q13"]}
QTYPE = {q: t for t, qs in TYPES.items() for q in qs}
START = {"C": "index.json", "C2": "CORPUS_MAP.md"}
NOT_DOCS = ("index.json", "sections.json", "CORPUS_MAP.md")
_URL = re.compile(r"https?://[^\s\"'<>)\]\\]+")

grades = {(g["agent"], g["arm"], g["question_id"], str(g["run"])): g
          for g in json.loads((HERE / "grades_r3.json").read_text(encoding="utf-8"))["grades"]}


def is_doc(u):
    return CORPUS in u and "/processed/" in u and not any(n in u for n in NOT_DOCS)


def derive(agent, r, opened, shown, ordered=None):
    """opened / shown: URLs (or tool-call argument strings) the run opened / was shown, in order."""
    arm = r["arm"]
    corpus = [u for u in opened if CORPUS in u]
    docs = [u for u in corpus if is_doc(u)]
    refs = {("tag" if TAG in u else "main") for u in docs}
    # A web fetch names the page; a Copilot file read names the site repository and the path.
    llms_at = next((i for i, u in enumerate(opened)
                    if SITE_LLMS in u or ("llms.txt" in u and "ResStock.github.io" in u)), None)
    corpus_at = next((i for i, u in enumerate(opened) if CORPUS in u), None)
    if arm in START:
        route = "given in the prompt"
    elif corpus_at is None:
        route = "none"
    elif llms_at is not None and llms_at < corpus_at:
        route = "site llms.txt"
    elif agent.startswith("copilot"):
        route = "GitHub search or file read"
    else:
        route = "web search result" if any(CORPUS in u for u in shown) else "other"
    g = grades[(agent, arm, r["question_id"], r["run"])]
    return {
        "round": r["round"], "arm": arm, "agent": agent, "question_id": r["question_id"], "run": r["run"],
        "question_type": QTYPE[r["question_id"]], "tool_version": r["tool_version"],
        "model": r.get("model_served") or r["model_requested"], "tokens_total": r["tokens_total"],
        "seconds": r["seconds"],
        "reached_corpus": "yes" if corpus else "no",
        "read_corpus_document": "yes" if docs else "no",
        "used_section_file": "yes" if any("/sections/" in u for u in docs) else "no",
        "start_opens": sum(START[arm] in u for u in corpus) if arm in START else "",
        "corpus_in_results": "yes" if corpus or any(CORPUS in u for u in shown) else "no",
        "opened_site_llms_txt": "yes" if llms_at is not None else "no",
        "route_to_corpus": route,
        "corpus_ref": "both" if len(refs) == 2 else (refs.pop() if refs else ""),
        "cited_corpus": "yes" if CORPUS in r["answer_text"] + " " + r.get("answer_urls", "") else "no",
        "read_this_folder": "yes" if any("site-link-baseline" in u for u in opened + shown) else "no",
        "correct": g["score"], "grading_note": g["note"],
    }


out = []
for r in csv.DictReader((HERE / "runs.csv").open(encoding="utf-8")):
    if r["round"] == "3":
        out.append(derive("codex", r, r["urls_opened"].split(), r["search_result_urls"].split()))
for r in csv.DictReader((HERE / "runs_claude.csv").open(encoding="utf-8")):
    if r["round"] == "3":
        out.append(derive("claude-code", r, r["urls_fetched"].split(), r["search_result_urls"].split()))
for r in csv.DictReader((HERE / "runs_copilot.csv").open(encoding="utf-8")):
    if r["round"] != "3":
        continue
    opened, shown = [], []
    for line in gzip.open(HERE / "logs" / r["raw_file"], "rt", encoding="utf-8"):
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        data = ev.get("data") or {}
        if ev.get("type") == "tool.execution_start":
            opened.append(json.dumps(data.get("arguments") or {}))
        elif ev.get("type") == "tool.execution_complete":
            if CORPUS in json.dumps(data.get("result") or {}):  # any mention, as round 1 counted it
                shown.append(CORPUS)
    agent = {"claude-sonnet-5.5": "copilot-claude", "gemini-4-argon": "copilot-gemini"}[r["model_requested"]]
    row = derive(agent, r, opened, shown)
    # A Copilot file read names owner, repo and path as separate arguments, not one URL.
    docs = [a for a in opened if CORPUS in a and "processed/" in a and not any(n in a for n in NOT_DOCS)]
    row["read_corpus_document"] = "yes" if docs else "no"
    row["used_section_file"] = "yes" if any("sections/" in a for a in docs) else "no"
    refs = {("tag" if TAG + '"' in a or "tags/" + TAG in a else "main") for a in docs}
    row["corpus_ref"] = "both" if len(refs) == 2 else (refs.pop() if refs else "")
    out.append(row)

with (HERE / "runs_r3_graded.csv").open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)
print(f"{len(out)} runs graded -> runs_r3_graded.csv; read this folder: "
      f"{sum(o['read_this_folder'] == 'yes' for o in out)}\n")

# ---- earlier rounds, from their own graded sheets ------------------------------------------
def earlier(path, agent_of, reach="reached_corpus"):
    rows = []
    for r in csv.DictReader((HERE / path).open(encoding="utf-8")):
        rows.append({"round": r["round"], "arm": r["arm"], "agent": agent_of(r), "question_type": QTYPE[r["question_id"]],
                     "tokens_total": r["tokens_total"], "reached_corpus": r[reach], "correct": r["correct"],
                     "read_corpus_document": r.get("read_corpus_document", r[reach] if r["arm"] == "A" else "")})
    return rows


prev = (earlier("runs_graded.csv", lambda r: "codex") + earlier("runs_bc_graded.csv", lambda r: "codex")
        + earlier("runs_r2_graded.csv", lambda r: "codex") + earlier("runs_claude_graded.csv", lambda r: "claude-code")
        + earlier("runs_copilot_graded.csv",
                  lambda r: {"claude-sonnet-5.5": "copilot-claude", "gemini-4-argon": "copilot-gemini"}[r["model_requested"]]))
everything = prev + out


def cell(rows):
    if not rows:
        return None
    tok = [int(r["tokens_total"]) for r in rows]
    return (len(rows), sum(float(r["correct"]) for r in rows), sum(r["reached_corpus"] == "yes" for r in rows),
            sum(r["read_corpus_document"] == "yes" for r in rows), st.median(tok), sum(tok))


print(f"{'agent':<16}{'arm':<4}{'round':<6}{'n':>4}{'correct':>9}{'reached':>9}{'read doc':>9}{'median tok':>12}{'total tok':>14}")
for agent in ("codex", "claude-code", "copilot-claude", "copilot-gemini"):
    for arm in ("A", "B", "C", "C2"):
        for rd in ("1", "2", "3"):
            c = cell([r for r in everything if (r["agent"], r["arm"], r["round"]) == (agent, arm, rd)])
            if c:
                print(f"{agent:<16}{arm:<4}{rd:<6}{c[0]:>4}{c[1]:>9}{c[2]:>9}{c[3]:>9}{c[4]:>12,.0f}{c[5]:>14,}")
    print()

print("correct of runs / median tokens, by question type (round 3 unless marked r1)")
cols = [("codex", "A", "1"), ("codex", "A", "3"), ("codex", "B", "3"), ("codex", "C", "3"), ("codex", "C2", "3"),
        ("claude-code", "A", "1"), ("claude-code", "A", "3"), ("claude-code", "B", "3"), ("claude-code", "C", "3"),
        ("claude-code", "C2", "3"), ("copilot-claude", "A", "1"), ("copilot-claude", "A", "3"),
        ("copilot-gemini", "A", "1"), ("copilot-gemini", "A", "3")]
for t in list(TYPES) + ["all"]:
    print(f"  {t}")
    for agent, arm, rd in cols:
        rows = [r for r in everything if (r["agent"], r["arm"], r["round"]) == (agent, arm, rd)
                and (t == "all" or r["question_type"] == t)]
        c = cell(rows)
        print(f"    {agent:<15} {arm:<3} r{rd}  {c[1]:>5} of {c[0]:<3} {c[4]:>10,.0f}")

print("\nround 3: route to the corpus (arm A), ref read, section files")
for agent in ("codex", "claude-code", "copilot-claude", "copilot-gemini"):
    for arm in ("A", "B", "C", "C2"):
        rows = [o for o in out if (o["agent"], o["arm"]) == (agent, arm)]
        if rows:
            print(f"  {agent:<15} {arm:<3} routes {dict(collections.Counter(o['route_to_corpus'] for o in rows))}"
                  f" | read doc {sum(o['read_corpus_document'] == 'yes' for o in rows)}"
                  f" | section file {sum(o['used_section_file'] == 'yes' for o in rows)}"
                  f" | ref {dict(collections.Counter(o['corpus_ref'] for o in rows if o['corpus_ref']))}"
                  f" | site llms.txt {sum(o['opened_site_llms_txt'] == 'yes' for o in rows)}"
                  f" | cited {sum(o['cited_corpus'] == 'yes' for o in rows)}"
                  f" | in results {sum(o['corpus_in_results'] == 'yes' for o in rows)}")

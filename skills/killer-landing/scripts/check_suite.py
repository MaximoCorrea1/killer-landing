"""Functional validation of the killer-landing suite (killer-landing, killer-visuals, killer-motion).

Run after any edit to the suite:  python scripts/check_suite.py
Checks (exit 1 on any error):
  1. Each skill has SKILL.md with frontmatter: name == folder, [a-z0-9-], description <= 1024
     chars and starting "Use when"; warns when a SKILL.md body exceeds 500 lines.
  2. Every file path mentioned in the suite's markdown resolves (relative to that skill's root,
     or ../<skill>/ for cross-skill links).
  3. Every rule ID cited anywhere in the suite exists in a rule file (or is listed as Retired).
  4. Rule files pass scripts/rule_index.py --check (schema, unique IDs, relations).
  5. Every script compiles; the reference database parses (scripts/refq.py check).
"""
import glob, os, py_compile, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
SUITE = os.path.dirname(SKILL)
SKILLS = ["killer-landing", "killer-visuals", "killer-motion"]
ID_RE = r"\b(?:3D|[A-Z][A-Z0-9]*)-\d{3}\b"
PREFIXES = {"BRAND", "ART", "TYPO", "COLOR", "COMP", "LAYOUT", "SPACE", "HERO", "NAV", "SECT", "COPY", "IMG", "ILLUS",
            "3D", "SURF", "SHADOW", "MOTION", "INTERACT", "RESP", "A11Y", "PERF", "IMPL", "QA", "REVIEW", "ANTI"}
PATH_RE = re.compile(r"(?<![\w/.-])((?:\.\./(?:killer-landing|killer-visuals|killer-motion)/)?"
                     r"(?:knowledge|workflow|rules|review|templates|references-db|scripts|evolution)/[\w./-]+?\.(?:md|py|yaml|json))")
TOP_RE = re.compile(r"(?<![\w/.-])((?:\.\./(?:killer-landing|killer-visuals|killer-motion)/)?"
                    r"(?:SKILL|rules|recipes|asset-decision-tree|sourcing-and-licensing|motion-system|verification)\.md)\b")
errors, warnings = [], []


def frontmatter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, text[m.end():]


for sk in SKILLS:
    p = os.path.join(SUITE, sk, "SKILL.md")
    if not os.path.exists(p):
        errors.append(f"{sk}: SKILL.md missing"); continue
    fm, body = frontmatter(p)
    if fm is None:
        errors.append(f"{sk}: no YAML frontmatter"); continue
    if fm.get("name") != sk or not re.fullmatch(r"[a-z0-9-]+", fm.get("name", "")):
        errors.append(f"{sk}: frontmatter name '{fm.get('name')}' must equal the folder name")
    d = fm.get("description", "")
    if not d.startswith("Use when"):
        errors.append(f"{sk}: description must start with 'Use when'")
    if len(d) > 1024:
        errors.append(f"{sk}: description {len(d)} chars > 1024")
    n = body.count("\n")
    if n > 500:
        warnings.append(f"{sk}: SKILL.md body {n} lines (> 500): move detail to supporting files")

# collect rule IDs (defined + retired)
defined, retired = set(), set()
for sk in SKILLS:
    for rf in glob.glob(os.path.join(SUITE, sk, "rules", "*-rules.md")) + glob.glob(os.path.join(SUITE, sk, "rules.md")):
        for line in open(rf, encoding="utf-8"):
            m = re.match(rf"^###\s+({ID_RE})", line)
            if m:
                defined.add(m.group(1))
            if line.lower().startswith("retired"):
                retired.update(re.findall(ID_RE, line))

GENERATED = {"INDEX.md", "CHECKLIST.md", "evidence-index.md"}
for sk in SKILLS:
    root = os.path.join(SUITE, sk)
    for md in glob.glob(os.path.join(root, "**", "*.md"), recursive=True):
        rel = os.path.relpath(md, SUITE).replace("\\", "/")
        if "/references-db/research/" in rel or "/references-db/observations/" in rel or "/evolution/task-records/" in rel:
            continue  # research evidence: historical paths and draft IDs are allowed there
        text = open(md, encoding="utf-8").read()
        for rx in (PATH_RE, TOP_RE):
            for m in rx.finditer(text):
                target = m.group(1)
                if "<" in target or "*" in target:
                    continue
                full = os.path.normpath(os.path.join(SUITE, target[3:]) if target.startswith("../") else os.path.join(root, target))
                if not os.path.exists(full):
                    errors.append(f"{rel}: path not found: {target}")
        if os.path.basename(md) in GENERATED:
            continue
        prose = re.sub(r"```.*?```", "", text, flags=re.S)  # IDs inside code examples are illustrations
        for rid in set(re.findall(ID_RE, prose)):
            pre = rid.rsplit("-", 1)[0]
            if pre in PREFIXES and rid not in defined and rid not in retired:
                errors.append(f"{rel}: cites unknown rule {rid}")

r = subprocess.run([sys.executable, os.path.join(HERE, "rule_index.py"), "--check"], capture_output=True, text=True)
first = (r.stdout.strip().splitlines() or ["(no output)"])[0]
if r.returncode:
    errors.append("rule_index.py --check failed: " + first)
for py in glob.glob(os.path.join(SUITE, "killer-*", "scripts", "*.py")):
    try:  # compile in memory: never write __pycache__ into the skill folder
        compile(open(py, encoding="utf-8").read(), py, "exec")
    except SyntaxError as e:
        errors.append(f"compile error: {os.path.relpath(py, SUITE)}: line {e.lineno}: {e.msg}")
q = subprocess.run([sys.executable, os.path.join(HERE, "refq.py"), "check"], capture_output=True, text=True)
if q.returncode or " 0 failed" not in q.stdout:
    errors.append("refq.py check: " + q.stdout.strip()[:200])

print(f"rules: {first}")
print(f"reference db: {q.stdout.strip()}")
print(f"{len(errors)} errors, {len(warnings)} warnings")
for w in warnings:
    print("  WARN", w)
for e in sorted(set(errors))[:80]:
    print("  ERR ", e)
sys.exit(1 if errors else 0)

"""refq — query the killer-landing visual reference database (stdlib only).

Records: REF-XXX.yaml files (schema: research/schema/reference-record.md).
Database dir: --db, else $KL_REFS, else the first existing of
  <here>/../references-db/refs, <here>/../research/refs, <here>/refs

Commands
  list                              id · site · source · primary aesthetic · hero composition
  get REF-011 [path]                one record, or one field (dotted path)
  fields <path> [<path> ...]        a field across all records (lists are flattened)
  find <path>~<regex> [...]         records matching every filter (case-insensitive)
  tags                              frequency of controlled-vocabulary tags
  obs <regex> [--region R]          observation lines (OBS-…) from batch logs
  check                             parse every record, report failures

Examples
  python refq.py find aesthetic~editorial hero.alignment~left        (5 refs tag editorial; 1 also left-aligned)
  python refq.py find visual_assets.type~3d hero.alignment~split
  python refq.py fields hero.headline.font_size_est_px typography.display.classification
  python refq.py obs "radius|radii" --region hero
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- mini YAML (block subset)
def _strip_comment(line):
    out, q = [], None
    for i, ch in enumerate(line):
        if q:
            if ch == q and not (q == '"' and i and line[i - 1] == "\\"):
                q = None
        elif ch in "\"'":
            if i == 0 or line[i - 1] in " \t[{,:-":
                q = ch
        elif ch == "#" and (i == 0 or line[i - 1] in " \t"):
            return "".join(out).rstrip()
        out.append(ch)
    return "".join(out).rstrip()


def _scalar(s):
    s = s.strip()
    if not s:
        return None
    if s[0] == '"' and s.endswith('"') and len(s) > 1:
        return json.loads(s) if "\\" in s else s[1:-1]
    if s[0] == "'" and s.endswith("'") and len(s) > 1:
        return s[1:-1].replace("''", "'")
    low = s.lower()
    if low in ("null", "~"):
        return None
    if low == "true":
        return True
    if low == "false":
        return False
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    if re.fullmatch(r"-?\d+\.\d*", s):
        return float(s)
    return s


def _flow(s, i=0):
    """Parse a flow collection or scalar starting at s[i]; return (value, next_index)."""
    while i < len(s) and s[i] in " \t\n":
        i += 1
    if i < len(s) and s[i] in "[{":
        close, is_list = ("]", True) if s[i] == "[" else ("}", False)
        i += 1
        res = [] if is_list else {}
        while True:
            while i < len(s) and s[i] in " \t\n,":
                i += 1
            if i >= len(s):
                raise ValueError("unterminated flow collection")
            if s[i] == close:
                return res, i + 1
            if is_list:
                v, i = _flow(s, i)
                res.append(v)
            else:
                k, i = _flow_scalar(s, i, key=True)
                while i < len(s) and s[i] in " \t":
                    i += 1
                if i < len(s) and s[i] == ":":
                    i += 1
                v, i = _flow(s, i)
                res[str(k)] = v
    return _flow_scalar(s, i)


def _flow_scalar(s, i, key=False):
    if s[i] in "\"'":
        q, j = s[i], i + 1
        while j < len(s):
            if s[j] == q:
                if q == "'" and j + 1 < len(s) and s[j + 1] == "'":
                    j += 2; continue
                if q == '"' and s[j - 1] == "\\":
                    j += 1; continue
                break
            j += 1
        return _scalar(s[i:j + 1]), j + 1
    j = i
    stops = ",]}:" if key else ",]}"
    while j < len(s) and s[j] not in stops:
        if not key and s[j] == ":" and j + 1 < len(s) and s[j + 1] == " " and False:
            break
        j += 1
    return _scalar(s[i:j]), j


def _split_kv(text):
    q = None
    for i, ch in enumerate(text):
        if q:
            if ch == q:
                q = None
        elif ch in "\"'" and (i == 0):
            q = ch
        elif ch == ":" and (i + 1 == len(text) or text[i + 1] in " \t"):
            return text[:i].strip(), text[i + 1:].strip()
    return None


def load_yaml(text):
    lines = []
    for raw in text.splitlines():
        if raw.strip() in ("---", "..."):
            continue
        c = _strip_comment(raw.replace("\t", "  "))
        if c.strip():
            lines.append((len(c) - len(c.lstrip(" ")), c.strip(), raw))
    val, i = _block(lines, 0, lines[0][0] if lines else 0)
    return val


def _collect_flow(lines, i, first):
    buf, depth = first, sum(first.count(o) - first.count(c) for o, c in ("[]", "{}"))
    while depth > 0 and i + 1 < len(lines):
        i += 1
        buf += " " + lines[i][1]
        depth = sum(buf.count(o) - buf.count(c) for o, c in ("[]", "{}"))
    return _flow(buf)[0], i


def _value(lines, i, ind, rest):
    """Value after 'key:' or '- '. Returns (value, next_i)."""
    if rest in ("|", "|-", "|+", ">", ">-", ">+"):
        j, buf = i + 1, []
        while j < len(lines) and lines[j][0] > ind:
            buf.append(lines[j][1]); j += 1
        return ("\n" if rest[0] == "|" else " ").join(buf), j
    if rest.startswith(("[", "{")):
        v, j = _collect_flow(lines, i, rest)
        return v, j + 1
    if rest:
        j, buf = i + 1, [rest]
        while j < len(lines) and lines[j][0] > ind and not lines[j][1].startswith("- ") and not _split_kv(lines[j][1]):
            buf.append(lines[j][1]); j += 1
        return _scalar(" ".join(buf)), j
    if i + 1 < len(lines) and (lines[i + 1][0] > ind or (lines[i + 1][0] == ind and lines[i + 1][1].startswith("- "))):
        return _block(lines, i + 1, lines[i + 1][0])
    return None, i + 1


def _block(lines, i, ind):
    if i >= len(lines):
        return None, i
    if lines[i][1].startswith("- ") or lines[i][1] == "-":
        out = []
        while i < len(lines) and lines[i][0] == ind and (lines[i][1].startswith("- ") or lines[i][1] == "-"):
            rest = lines[i][1][2:].strip() if lines[i][1] != "-" else ""
            kv = _split_kv(rest) if rest and not rest.startswith(("[", "{", '"', "'")) else None
            if kv:  # mapping starting on the dash line
                sub_ind = ind + 2
                lines[i] = (sub_ind, rest, lines[i][2])
                v, i = _mapping(lines, i, sub_ind)
                out.append(v)
            else:
                v, i = _value(lines, i, ind, rest)
                out.append(v)
        return out, i
    return _mapping(lines, i, ind)


def _mapping(lines, i, ind):
    out = {}
    while i < len(lines) and lines[i][0] == ind and not lines[i][1].startswith("- "):
        kv = _split_kv(lines[i][1])
        if not kv:
            raise ValueError(f"cannot parse line: {lines[i][2].strip()[:80]}")
        k, rest = kv
        k = _scalar(k) if k[:1] in "\"'" else k
        v, i = _value(lines, i, ind, rest)
        out[str(k)] = v
    return out, i


# ---------------------------------------------------------------- database
def db_dir(arg=None):
    for d in [arg, os.environ.get("KL_REFS"), os.path.join(HERE, "..", "references-db", "refs"),
              os.path.join(HERE, "..", "research", "refs"), os.path.join(HERE, "refs")]:
        if d and os.path.isdir(d):
            return os.path.abspath(d)
    sys.exit("reference database not found (use --db)")


def load_all(d):
    recs, errs = {}, []
    for f in sorted(glob.glob(os.path.join(d, "REF-*.yaml"))):
        try:
            r = load_yaml(open(f, encoding="utf-8").read()) or {}
            recs[r.get("id") or os.path.basename(f)[:7]] = r
        except Exception as e:
            errs.append((os.path.basename(f), str(e)))
    return recs, errs


def get(o, path):
    cur = [o]
    for part in path.split("."):
        nxt = []
        for c in cur:
            if isinstance(c, list):
                for el in c:
                    if isinstance(el, dict) and part in el:
                        nxt.append(el[part])
            elif isinstance(c, dict) and part in c:
                nxt.append(c[part])
        cur = nxt
    flat = []
    for c in cur:
        flat.extend(c if isinstance(c, list) else [c])
    return [x for x in flat if x not in (None, "", [], {})]


def short(v, n=110):
    if isinstance(v, list):
        s = ", ".join(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in v)
    else:
        s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[: n - 3] + "..."


def main(argv):
    db = None
    if "--db" in argv:
        k = argv.index("--db"); db = argv[k + 1]; del argv[k:k + 2]
    if not argv:
        print(__doc__); return
    cmd, args = argv[0], argv[1:]
    if cmd == "obs":
        region = None
        if "--region" in args:
            k = args.index("--region"); region = args[k + 1]; del args[k:k + 2]
        pat = re.compile(args[0], re.I)
        base = os.path.dirname(db_dir(db))
        files = glob.glob(os.path.join(base, "analysts", "*.md")) + glob.glob(os.path.join(base, "observations", "*.md"))
        for f in sorted(files):
            for line in open(f, encoding="utf-8"):
                if "OBS-" in line and pat.search(line) and (not region or re.search(r"\|\s*" + re.escape(region), line, re.I)):
                    print(line.strip()[:300])
        return
    recs, errs = load_all(db_dir(db))
    if cmd == "check":
        print(f"{len(recs)} parsed, {len(errs)} failed")
        for f, e in errs:
            print(" FAIL", f, e)
        return
    if errs:
        print(f"[warn] {len(errs)} records failed to parse; run `check`", file=sys.stderr)
    if cmd == "list":
        for k, r in recs.items():
            print(f"{k} | {short(get(r,'identity.site'),24)} | {short(get(r,'identity.source_type'),20)} | "
                  f"{short(get(r,'aesthetic.primary'),40)} | {short(get(r,'hero.composition'),40)}")
    elif cmd == "get":
        r = recs.get(args[0])
        print(json.dumps(get(r, args[1]) if len(args) > 1 else r, indent=1, ensure_ascii=False))
    elif cmd == "fields":
        for k, r in recs.items():
            print(k, " | ".join(f"{p}={short(get(r, p), 160)}" for p in args))
    elif cmd == "find":
        flt = [a.split("~", 1) for a in args]
        for k, r in recs.items():
            if all(any(re.search(rx, short(v, 10_000), re.I) for v in get(r, p)) for p, rx in flt):
                print(f"{k} | {short(get(r,'identity.site'),24)} | " + " | ".join(f"{p}={short(get(r,p),70)}" for p, _ in flt))
    elif cmd == "index":
        from collections import defaultdict
        root = os.environ.get("KL_CORPUS", "$KL_CORPUS (not set)")
        out = ["# Reference database index", "",
               f"Generated by `python scripts/refq.py index`. Corpus root (images, tiles, crops): `{root}`. "
               "Paths below are relative to it. Records: `refs/REF-0XX.yaml` next to this file.", "",
               "Query first, then LOOK at the images: a record is a description, the image is the evidence. "
               "research/ next to this file holds the corrected studies as evidence: grep it, never load a file whole.", "",
               "## References", "", "| ID | Site | Source | Primary aesthetic | Hero | Original | Tiles / crops |", "|---|---|---|---|---|---|---|"]
        for k, r in recs.items():
            f = get(r, "identity.files.original")
            out.append(f"| {k} | {short(get(r,'identity.site'),30)} | {short(get(r,'identity.source_type'),14)} | "
                       f"{short(get(r,'aesthetic.primary'),40)} | {short(get(r,'hero.composition'),32)} | {short(f,60)} | "
                       f"research/tiles/{k}/ · research/crops/{k}/ |")
        for p, title in [("aesthetic.primary", "Aesthetic (primary)"), ("aesthetic.secondary", "Aesthetic (secondary)"),
                         ("hero.composition", "Hero composition"), ("hero.alignment", "Hero alignment"),
                         ("typography.display.classification", "Display type class"), ("visual_assets.type", "Asset type"),
                         ("sections.type", "Section type"), ("identity.category", "Industry"),
                         ("implementation_complexity", "Implementation complexity"), ("aesthetic.mode", "Light/dark")]:
            inv = defaultdict(set)
            for k, r in recs.items():
                for v in get(r, p):
                    v = str(v).strip().lower()
                    if len(v) <= 40:
                        inv[v].add(k)
            out += ["", f"## By {title.lower()}", "", "| Tag | References |", "|---|---|"]
            out += [f"| {t} | {', '.join(sorted(ids))} |" for t, ids in sorted(inv.items(), key=lambda x: -len(x[1]))]
        print("\n".join(out))
    elif cmd == "tags":
        from collections import Counter
        for p in ["aesthetic.primary", "aesthetic.secondary", "hero.composition", "hero.alignment",
                  "hero.nav.style", "typography.display.classification", "sections.type",
                  "visual_assets.type", "implementation_complexity", "identity.category"]:
            c = Counter(str(v).lower() for r in recs.values() for v in get(r, p))
            print(f"\n{p}: " + ", ".join(f"{t}({n})" for t, n in c.most_common()))
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])

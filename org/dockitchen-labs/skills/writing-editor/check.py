#!/usr/bin/env python3
"""Part 1 checker for copy in the house style (skills/writing-editor/SKILL.md).

Usage:  python3 check.py <file> [<file> ...]
        python3 check.py --list          # show the ban list it parsed

Loads the banned vocabulary out of SKILL.md rule 3 and the hedge list out of
rule 7, so the script and the skill cannot drift apart. Exit 1 if any hard
check fails.
"""
import re, sys, os, unicodedata

SKILL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'SKILL.md')

BAN_LABELS = ('Filler words and metaphors', 'Inflated symbolism',
              'Editorializing wind-ups', 'Bureaucratic longhand',
              'Transition filler', 'Weasel attribution')
SOFT_QUALIFIERS = ('metaphor', 'verb', 'filler', 'non-literal', 'its place')


def load_lists():
    """Parse banned terms (hard, soft) and hedges out of SKILL.md."""
    txt = open(SKILL, encoding='utf-8').read()
    hard, soft = set(), set()
    for line in txt.split('\n'):
        m = re.match(r'\*\*(' + '|'.join(map(re.escape, BAN_LABELS)) + r')\.\*\*\s*(.*)', line)
        if not m:
            continue
        for raw in m.group(2).split(','):
            item = raw.strip()
            paren = ' '.join(re.findall(r'\(([^)]*)\)', item))
            item = re.sub(r'\([^)]*\)', '', item).strip().strip('."').strip()
            # the label's prose sentences ride along on the first/last term
            frags = [f.strip() for f in item.split('. ') if f.strip()]
            frags = [f for f in frags if f[0].islower()]
            if not frags:
                continue          # drops the label's prose sentences
            item = frags[0]
            variants = [item]
            if '/' in item:       # "in today's fast-paced/data-driven/competitive world"
                pre, rest = item.split('/', 1)
                words = pre.split()
                head, first = ' '.join(words[:-1]), words[-1]
                opts = [first] + rest.split('/')
                tail = opts[-1].split()[1:] if len(opts[-1].split()) > 1 else []
                opts[-1] = opts[-1].split()[0]
                variants = [' '.join(filter(None, [head, o] + tail)) for o in opts]
            bucket = soft if any(q in paren for q in SOFT_QUALIFIERS) else hard
            bucket.update(v.lower() for v in variants if v)
    hedges = set()
    m = re.search(r'(?m)^Cut: (.+)$', txt)
    if m:
        hedges = {w.strip().strip('.') for w in m.group(1).split(',') if w.strip()}
    return sorted(hard), sorted(soft), sorted(hedges)


SHAPES = [
    (r"\b(?:it'?s|that'?s|this is)\s+not\s+just\b",           "negation-contrast: \"not just X, it's Y\""),
    (r"\b(?:is|are|was|were|isn'?t|aren'?t)\s*n?o?t?\s*just about\b", "negation-contrast: \"isn't just about\""),
    (r"\bnot only\b[^.]{0,80}\bbut also\b",                    "\"not only X but also Y\""),
    (r",\s*(?:ensuring|highlighting|emphasizing|reflecting|demonstrating|showcasing|allowing)\b", "participle tail"),
    (r"(?m)^\s*[-*+]\s*\*\*[^*\n]{1,40}\*\*\s*:?",             "bold-label bullet"),
    (r"\b(?:this|it|that)\s+(?:is\s+not|isn'?t)\s+about\b",      "negation-contrast: \"this isn't about X\""),
    (r"\bno\s+[^.\n]{1,30}\.\s+no\s+[^.\n]{1,30}\.\s+just\b", "staccato negation triad: \"No X. No Y. Just Z.\""),
    (r"\bthis is where\b[^.\n]{0,40}\bcomes in\b",              "\"this is where X comes in\""),
    (r"in today'?s\s[^.\n]{0,40}\bworld\b",                    "\"in today's ... world\""),
    (r"\bin order to\b",                                       "bureaucratic longhand"),
]
PASSIVE = r"\b(?:was|were|is|are|been|being)\s+(?:\w+ly\s+)?\w+\s+by\b"


def strip_noise(text):
    """Blank out fenced code, tables, and URLs so they are not scanned."""
    out, fence = [], False
    for line in text.split('\n'):
        if line.strip().startswith('```'):
            fence = not fence
            out.append('')
            continue
        if fence or line.strip().startswith('|'):
            out.append('')
            continue
        out.append(re.sub(r'https?://\S+', '', line))
    return '\n'.join(out)


def sentences(text):
    prose = re.sub(r'(?m)^#+ .*$', '', text)
    prose = re.sub(r'(?m)^\s*[-*\d]+[.)]?\s', '', prose)
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+', prose) if len(s.strip().split()) > 1]


def check(path, hard, soft, hedges):
    raw = open(path, encoding='utf-8').read()
    text = strip_noise(raw)
    lines = text.split('\n')
    fails, warns = [], []

    def scan(pattern, label, bucket, flags=re.I):
        for i, line in enumerate(lines, 1):
            for m in re.finditer(pattern, line, flags):
                ctx = line.strip()
                ctx = ctx[max(0, m.start() - 40):m.end() + 40].strip()
                bucket.append((i, label, ctx))

    for ch, name in (('—', 'em dash'), ('–', 'en dash')):
        scan(re.escape(ch), name, fails)
    for term in hard:
        scan(r'\b' + re.escape(term).replace(r'\ ', r'\s+') + r'\b', f'banned: "{term}"', fails)
    for term in soft:
        scan(r'\b' + re.escape(term).replace(r'\ ', r'\s+') + r'\b', f'check in context: "{term}"', warns)
    for pat, label in SHAPES:
        scan(pat, label, fails)
    for h in hedges:
        pat = r'\b' + re.escape(h) + r'\b'
        if h == 'rather':
            pat += r'(?!\s+than)'      # "rather than" is a comparison, not a hedge
        scan(pat, f'hedge: "{h}"', warns)
    scan(PASSIVE, 'passive voice', warns)

    S = sentences(text)
    L = [len(s.split()) for s in S] or [0]
    avg = sum(L) / len(L)
    paras = [p for p in re.split(r'\n\s*\n', text) if p.strip() and not p.strip().startswith('#')]
    one_liners = sum(1 for p in paras if len(sentences(p)) == 1)
    runs = sum(1 for i in range(len(L) - 2)
               if max(L[i:i + 3]) - min(L[i:i + 3]) <= 3 and min(L[i:i + 3]) >= 10)
    bold = len(re.findall(r'\*\*[^*]+\*\*', text))

    print(f"\n=== {path} ===")
    print(f"words {len(text.split())} | sentences {len(S)} | avg {avg:.1f}w | longest {max(L)}w")
    print(f"under 8 words: {sum(1 for x in L if x < 8)} | over 35 words: {sum(1 for x in L if x > 35)}")
    print(f"one-sentence paragraphs: {one_liners} | 3-in-a-row same length: {runs} | bold spans: {bold}")

    if fails:
        print(f"\nFAIL ({len(fails)})")
        for ln, label, ctx in fails:
            print(f"  L{ln}: {label}\n        ...{ctx}...")
    if warns:
        print(f"\nJUDGMENT ({len(warns)})")
        for ln, label, ctx in warns:
            print(f"  L{ln}: {label}  ...{ctx}...")

    notes = []
    if avg > 18:            notes.append(f"avg sentence {avg:.1f}w is above the mid-teens target (rule 6)")
    if sum(1 for x in L if x < 8) < 2: notes.append("fewer than two sentences under 8 words (rule 11)")
    if one_liners == 0:     notes.append("no one-sentence paragraph (rule 10)")
    if runs:                notes.append(f"{runs} places with 3 consecutive same-length sentences (rule 11)")
    if bold > len(text.split()) / 250: notes.append(f"{bold} bold spans is heavy (style defaults)")
    if max(L) > 45:         notes.append(f"longest sentence is {max(L)}w, split it")
    if notes:
        print("\nNOTES")
        for n in notes: print("  -", n)
    if not fails and not notes:
        print("\nPart 1 clean.")
    return 1 if fails else 0


if __name__ == '__main__':
    hard, soft, hedges = load_lists()
    if '--list' in sys.argv:
        print(f"hard ({len(hard)}):\n  " + ', '.join(hard))
        print(f"\nsoft ({len(soft)}):\n  " + ', '.join(soft))
        print(f"\nhedges ({len(hedges)}):\n  " + ', '.join(hedges))
        sys.exit(0)
    files = [a for a in sys.argv[1:] if not a.startswith('-')]
    if not files:
        print(__doc__); sys.exit(2)
    sys.exit(max(check(f, hard, soft, hedges) for f in files))

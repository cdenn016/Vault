r"""Apply a prose patch to agent_message_passing_supplement.tex and check that only prose changed.

Usage:  python apply_voice_patch.py <patch file> [--dry]

A patch file is a sequence of blocks

    @@ <line number>
    <the new text of that line, on one line>

Line numbers refer to the supplement as it stood before the prose revision
(supplement_before_voice.tex), which has the same line structure as the working file: a patch
replaces one line by one line and never adds or removes a line. For every patched line the script
compares the new text with the ORIGINAL line and refuses the patch if any of the following differ:

  * the set of inline math segments ($...$ and \(...\)),
  * the set of \ref, \eqref and \cite targets, and of \texttt{...} strings,
  * the multiset of numerals that stand outside math,
  * the sequence of structural commands (\begin, \end, \item, \label, sectioning),

or if the new text contains a spacing macro, an em dash, or a word from the author's banned list.
Multiset differences in math segments (a symbol repeated or no longer repeated) are reported as
notes and do not block the patch.
"""
import io
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "..", "agent_message_passing_supplement.tex")
ORIG = os.path.join(HERE, "supplement_before_voice.tex")

BANNED = re.compile(
    r"key insight|crucially|critically|notably|importantly|fundamentally|essentially|leverag|underscor|delve|"
    r"tapestry|landscape|\brealm|pivotal|paramount|intricate|multifaceted|nuanced|holistic|seamless|showcase|"
    r"foster|bolster|\bharness|unlock|elevate|navigat|shed light|testament|serves as|stands as|worth noting|"
    r"important to note|in essence|at its core|in summary|in conclusion|furthermore|moreover|not just|"
    r"plays a crucial role|\u2014|---", re.I)
MATH = re.compile(r"(?<!\\)\$(?:\\.|[^$\\])*\$|\\\((?:.|\n)*?\\\)")
REFS = re.compile(r"\\(?:ref|eqref|citep|citet|cite|citealp|citeauthor)(?:\[[^\]]*\])*\{[^}]*\}")
TT = re.compile(r"\\texttt\{(?:[^{}]|\{[^{}]*\})*\}")
STRUCT = re.compile(r"\\(?:begin|end|label|section|subsection|subsubsection|paragraph|caption)\{[^}]*\}|\\item\b|\\\\")
NUM = re.compile(r"(?<![A-Za-z\\])\d+(?:[.,]\d+)*")


def norm(seg: str) -> str:
    return re.sub(r"\s+", " ", seg.strip())


def facts(line: str) -> dict:
    math = [norm(m) for m in MATH.findall(line)]
    rest = MATH.sub(" MATH ", line)
    refs = [norm(m) for m in REFS.findall(rest)]
    tts = [norm(m) for m in TT.findall(rest)]
    struct = [norm(m) for m in STRUCT.findall(rest)]
    bare = STRUCT.sub(" ", TT.sub(" ", REFS.sub(" ", rest)))
    nums = NUM.findall(bare)
    return {"math": math, "refs": refs, "tt": tts, "struct": struct, "nums": nums}


def read_patch(path: str) -> dict:
    blocks, cur = {}, None
    for raw in io.open(path, encoding="utf-8").read().split("\n"):
        m = re.match(r"^@@ (\d+)\s*$", raw)
        if m:
            cur = int(m.group(1))
            assert cur not in blocks, "line %d patched twice" % cur
            blocks[cur] = []
        elif cur is not None and raw.strip():
            blocks[cur].append(raw)
    out = {}
    for n, parts in blocks.items():
        assert len(parts) == 1, "line %d: a patch must be exactly one line of text (%d found)" % (n, len(parts))
        out[n] = parts[0]
    return out


def main() -> int:
    dry = "--dry" in sys.argv
    patch = read_patch(sys.argv[1])
    orig = io.open(ORIG, encoding="utf-8").read().split("\n")
    work = io.open(WORK, encoding="utf-8").read().split("\n")
    assert len(orig) == len(work), "line structure of the working file has changed"
    errors, notes = [], []
    for n in sorted(patch):
        old, new = orig[n - 1], patch[n]
        fo, fn = facts(old), facts(new)
        if set(fo["math"]) != set(fn["math"]):
            errors.append((n, "math lost: %s | math added: %s" % (sorted(set(fo["math"]) - set(fn["math"])), sorted(set(fn["math"]) - set(fo["math"])))))
        elif Counter(fo["math"]) != Counter(fn["math"]):
            diff = (Counter(fn["math"]) - Counter(fo["math"])) + (Counter(fo["math"]) - Counter(fn["math"]))
            notes.append((n, "math repeated differently: %s" % sorted(diff)))
        for key in ("refs", "tt"):
            if set(fo[key]) != set(fn[key]):
                errors.append((n, "%s lost: %s | added: %s" % (key, sorted(set(fo[key]) - set(fn[key])), sorted(set(fn[key]) - set(fo[key])))))
        if Counter(fo["nums"]) != Counter(fn["nums"]):
            errors.append((n, "numerals lost: %s | added: %s" % (sorted((Counter(fo["nums"]) - Counter(fn["nums"])).elements()), sorted((Counter(fn["nums"]) - Counter(fo["nums"])).elements()))))
        if fo["struct"] != fn["struct"]:
            errors.append((n, "structure changed: %s -> %s" % (fo["struct"], fn["struct"])))
        b = BANNED.search(MATH.sub(" ", new))
        if b:
            errors.append((n, "banned wording: %r" % b.group(0)))
        if re.search(r"\\[;,!](?![a-zA-Z])", new):
            errors.append((n, "spacing macro"))
        if new.count("{") != new.count("}"):
            errors.append((n, "unbalanced braces"))
    for n, msg in notes:
        print("note  line %d: %s" % (n, msg))
    for n, msg in errors:
        print("ERROR line %d: %s" % (n, msg))
    if errors:
        print("%d error(s); nothing written" % len(errors))
        return 1
    if not dry:
        for n, new in patch.items():
            work[n - 1] = new
        io.open(WORK, "w", encoding="utf-8", newline="\n").write("\n".join(work))
    changed = sum(1 for a, b in zip(orig, work) if a != b)
    print("%s %d line(s); %d line(s) of the supplement now differ from the original" % ("checked" if dry else "applied", len(patch), changed))
    return 0


if __name__ == "__main__":
    sys.exit(main())

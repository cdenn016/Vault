import re, glob, os, sys
root = sys.argv[1]
files = sorted(glob.glob(os.path.join(root, "*.tex")))
labels = {}
for f in files:
    txt = open(f, encoding="utf-8").read()
    for m in re.finditer(r"\\label\{([^}]+)\}", txt):
        line = txt.count("\n", 0, m.start()) + 1
        labels.setdefault(m.group(1), []).append((os.path.basename(f), line))
dups = {k: v for k, v in labels.items() if len(v) > 1}
print("duplicate labels:", dups)
scope = ["05_section.tex", "06_section.tex", "07_section.tex", "09_section.tex", "10_section.tex", "11_section.tex"]
for s in scope:
    txt = open(os.path.join(root, s), encoding="utf-8").read()
    for m in re.finditer(r"\\(?:eq)?ref\{([^}]+)\}", txt):
        line = txt.count("\n", 0, m.start()) + 1
        key = m.group(1)
        tgt = labels.get(key)
        print(f"{s}:{line}\t{key}\t-> {tgt if tgt else 'MISSING'}")
    for m in re.finditer(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", txt):
        line = txt.count("\n", 0, m.start()) + 1
        print(f"{s}:{line}\tCITE {m.group(1)}")

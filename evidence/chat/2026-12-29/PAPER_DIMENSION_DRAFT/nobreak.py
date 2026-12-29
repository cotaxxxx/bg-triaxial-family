"""Copy a Markdown file, joining relations in running text with no-break spaces.  usage: nobreak.py IN OUT"""
import re, sys
s = open(sys.argv[1]).read()
parts = re.split(r"(\$\$.*?\$\$|\A---.*?\n---\n)", s, flags=re.S)
rel = r" ([<>=≤≥≈≠→]) "
for i in range(0, len(parts), 2):
    seg = re.split(r"(\$[^$\n]+\$)", parts[i]); seg = ["${%s}$" % x[1:-1] if j % 2 and len(x) < 22 else x for j, x in enumerate(seg)]; t = "".join(x if j % 2 == 0 else "\x00%d\x00" % j for j, x in enumerate(seg))
    for _ in range(3): t = re.sub(rel, "\u00a0\\1\u00a0", t)
    t = re.sub(r"(\b\d?[dm]) ([−+]) (\d)", "\\1\u00a0\\2\u00a0\\3", t)  # dm
    parts[i] = re.sub("\x00(\\d+)\x00", lambda m: seg[int(m[1])], t)
open(sys.argv[2], "w").write("".join(parts))

# Verification

## Build

Run the three shell blocks in order in the same POSIX shell, starting in the repository root. Use a fresh checkout for each run. Apart from `.git`, the root must contain exactly the ten files listed or named in the inventory check. The build creates `pdftex/` and `xetex/`. To run only the finite checks, go straight to [Computation](#computation).

The recorded builds used pdfLaTeX (TeX Live 2026), Tectonic 0.17.0 with its bundle cached, Poppler (`pdfinfo` and `pdftotext`), Python 3.14.10 and SymPy 1.14.0. Only `real_descent.py` uses SymPy. For a first build with network access, omit `--only-cached` to let Tectonic fetch its bundle.

The check compares seven SHA-256 digests. It checks only the presence and file type of `README.md`, `CITATION.cff` and `VERIFY.md`. The first two change when a DOI is assigned.

```sh
set -eu
export SOURCE_DATE_EPOCH=1797811200
python3 -IB - <<'PY'
from pathlib import Path
from hashlib import sha256
expected = {
    "LICENSE": "c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4",
    "colour_crossing.py": "ddecfd0ce73fa4aed92363f995babb19811760d980ceb4f5afb795d3e6e5fb6f",
    "matrix_energy.py": "c5e524fa2cb98d33e9b2184238e500a0cdbe89ab7c8ccf3f2487e6f5c882e4ec",
    "paper.tex": "c60b265f509101cfef3f21b9b32410416953e63e4aa3d9ac01bd7ffb223e69fa",
    "real_descent.py": "a89371e76604d7c50fd2e060bae1261e5a4e019500a60d659c08c876b8101bb8",
    "return_areas.py": "b4ace1b6b88a23764b21cd12104e9b61c80e051b5e100e34d153d99d93238a8e",
    "width_schedule.py": "fa914693e7a81252df693da90d5915a5703fb1dd2be78d0715c24c308383d909",
}
files = {p.name for p in Path(".").iterdir() if p.name != ".git"}
if files != set(expected) | {"README.md", "CITATION.cff", "VERIFY.md"}:
    raise SystemExit(f"Unexpected inventory {sorted(files)}")
for name in files:
    assert Path(name).is_file(), name
for name, digest in sorted(expected.items()):
    assert sha256(Path(name).read_bytes()).hexdigest() == digest, name
    print(name, "OK")
PY
mkdir pdftex xetex
cp paper.tex pdftex/
cp paper.tex xetex/
(cd pdftex && for pass in 1 2 3; do
  pdflatex -interaction=nonstopmode -halt-on-error paper.tex > "pass$pass"
done)
(cd xetex && tectonic -X compile --only-cached --keep-logs paper.tex > build.log 2>&1)
for d in pdftex xetex; do
  if grep -Ei 'undefined|multiply defined|Overfull|Missing character|Rerun to get' "$d/paper.log"; then
    exit 1
  else
    status=$?
    [ "$status" -eq 1 ] || exit "$status"
  fi
  info=$(LC_ALL=C pdfinfo "$d/paper.pdf")
  pages=$(printf '%s\n' "$info" | awk '/^Pages:/ {print $2}')
  printf '%s %s pages\n' "$d" "$pages"
  [ "$pages" = 173 ] || exit 1
done
```

Expected output on standard output, apart from any tool diagnostics

```text
LICENSE OK
colour_crossing.py OK
matrix_energy.py OK
paper.tex OK
real_descent.py OK
return_areas.py OK
width_schedule.py OK
pdftex 173 pages
xetex 173 pages
```

## Computation

The five programs follow Appendix A in order. Each deliberately changes an index, order, sign or bound. The failure counts below record how often the tests detect those changes. Zero means that control did not distinguish the two cases. Each program should exit successfully.

```sh
for test in real_descent colour_crossing matrix_energy width_schedule return_areas; do
  python3 -IB "$test.py"
done
```

Expected output

```text
110 primitive choices checked
D=3 unsigned control fails at the constant term by -4
paths, missing-sign failures, reversed-order failures
(41472, 26880, 20736)
8 elements, 128 tests of each identity, 12 fail reversed products, 0 fail real-only pairing
16 elements, 1024 tests of each identity, 48 fail reversed products, 16 fail real-only pairing
144 schedules passed, short horizontal allowance detected
770 comparisons, 770 shared-layer errors, 526 unrestricted-lag errors
```

## Reproduction

Compare the section titles with the source and the statement labels and right-margin equation numbers with the lists below. The script compares the first occurrence of each recognised label and number. It uses a right margin of 518.74 pt for this layout. It does not check uniqueness, cross-references or proofs.

```sh
for d in pdftex xetex; do
  pdftotext -bbox "$d/paper.pdf" "$d/boxes"
  pdftotext -layout "$d/paper.pdf" "$d/text"
done
python3 -IB - <<'PY'
import re
import unicodedata
from pathlib import Path
def normal(text):
    return " ".join(unicodedata.normalize("NFKC", text).replace("–", "--").split())
source = Path("paper.tex").read_text(encoding="ascii")
titles = [normal(t) for t in re.findall(r"\\(?:sub)?section\{([^}]+)\}", source)]
assert len(titles) == 80
counts = (1, 3, 0, 25, 1, 1, 10, 15, 20)
numbers = [f"{i}.{j}" for i, n in enumerate(counts, 1) for j in range(1, n+1)]
statements = ["Theorem A", "Corollary B"]
for i, kinds in enumerate(["L", "PLLLPL", "L", "LLL", "PLL", "LLLPLLLP"], 3):
    for j, kind in enumerate(kinds, 1):
        statements.append(("Lemma" if kind == "L" else "Proposition") + f" {i}.{j}")
for d in ("pdftex", "xetex"):
    text = Path(d, "text").read_text(encoding="utf-8")
    heads, tags, claims = [], [], []
    for line in text.split("\n"):
        s = normal(line)
        title = re.match(r"(?:Appendix A|\d+(?:\.\d+)?)\. ([A-Z].*)", s)
        if title:
            heads.extend(t for t in titles if title[1] == t or title[1].startswith(t + "."))
        claim = re.match(r"((?:Theorem A|Corollary B|(?:Lemma|Proposition) \d+\.\d+))(?: \((?:Local tests at a crossing|The two special comparisons|Common marked realisation)\))?\.", s)
        if claim and claim[1] not in claims:
            claims.append(claim[1])
    # A citation can end a justified line at the tag margin.
    # Exclude inline numbers following a word at normal spacing.
    boxes = Path(d, "boxes").read_text(encoding="utf-8")
    words = re.findall(r'<word xMin="([.0-9]+)" yMin="([.0-9]+)" xMax="([.0-9]+)"[^>]*>(.*?)</word>', boxes)
    for i, (left, top, edge, word) in enumerate(words):
        tag = re.fullmatch(r"\((\d+\.\d+)\)", word)
        if not tag or abs(float(edge) - 518.74) >= 0.5:
            continue
        _, y, x, _ = words[i-1]
        if abs(float(top) - float(y)) < 0.5 and 0 <= float(left) - float(x) < 5:
            continue
        if tag[1] not in tags:
            tags.append(tag[1])
    assert heads == titles, (d, heads)
    assert claims == statements, (d, claims)
    assert tags == numbers, (d, tags)
print("ASCII source, 80 headings, 24 statements including Theorem A and Corollary B, 76 equations")
PY
```

Expected output

```text
ASCII source, 80 headings, 24 statements including Theorem A and Corollary B, 76 equations
```

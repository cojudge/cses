# CSES Problem Set (Cojudge pack)

The [CSES Problem Set](https://cses.fi/problemset/) as Cojudge stdio problems:
write a full program that reads stdin and writes stdout. One course, **CSES
Problem Set**, with a category per CSES section. Interactive problems are not
included yet (they need an interactor).

```bash
cojudge plugin install cojudge/cses     # or a local path
cojudge run    cses/weird-algorithm main.cpp
cojudge submit cses/weird-algorithm main.cpp
```

Requires a Cojudge version with stdio problem support (`"mode": "stdio"`).

## Contents

Each `problems/<slug>/` has `statement.md`, `metadata.json`, `samples/`,
`tests/`, a Java reference `Solution.java`, an editorial (`solution.md`) whose
implementation is also stored as `Solution.py` or `Solution.cpp`, and
`Checker.java` for problems that accept several correct outputs.

## Authoring (tools/, not installed)

- `tools/cses_list.tsv`: every CSES problem with its section and slug.
- `tools/src/<slug>/`: the source of each problem (see `tools/WORKER_GUIDE.md`).
  Introductory problems use the older `defs_*.py` / `java_refs.py` /
  `checkers.py` / `editorials.py` scripts.
- `python3 tools/build.py [slug...]`: regenerate problems and the course.
- `python3 tools/verify.py <slug...> | --section <section>`: build, install
  into the local plugin copy, and run/submit the reference and editorial
  solutions through the cojudge CLI.

## Credits and license

The problem ideas, titles and sample cases come from the CSES Problem
Set (https://cses.fi/problemset/, by Antti Laaksonen et al.) and are used
with credit. CSES states no license for the problem set, so no license
is claimed for the CSES-derived content and its redistribution is
pending the CSES authors' permission. The statements here are rewritten,
and the tests, solutions and checkers are original to this pack; that
original work is released under CC BY-NC-SA 4.0. See `LICENSE`.

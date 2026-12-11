#!/usr/bin/env python3
"""Build problems/ and courses/ for the CSES pack.

Sources
-------
* Introductory problems: legacy definitions in tools/defs_{a,b,c}.py plus
  java_refs.py / checkers.py / editorials.py (already-built files are kept).
* Every other problem: a self-contained folder tools/src/<slug>/ containing
    problem.py      metadata, statement, samples, gen(rng), optional solve(inp)
    Solution.java   reference solution (public class Main)          [required]
    Checker.java    output checker, when COMPARE == 'checker'        [optional]
    editorial.md    "## Approach" + "## Complexity Analysis" sections [required]
    Editorial.py | Editorial.cpp  readable editorial implementation   [required]
    Wrong.*         a wrong solution the judge must reject           [optional]
  See tools/WORKER_GUIDE.md for the full contract.

Expected outputs come from problem.solve() when defined, otherwise from
running Solution.java in the Java runtime image (tools/refrun.py).

Usage: python3 tools/build.py [slug ...]      (no args: everything)
"""
import csv
import gzip
import importlib.util
import json
import os
import random
import shutil
import sys
import time

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)

DEFAULT_TIME_LIMIT_MS = 2000  # CSES uses 1 s; Cojudge timing includes container overhead.
EXCLUDED_SECTIONS = {'interactive'}  # needs an interactor; not supported by the stdio judge yet


def problem_list():
    with open(os.path.join(TOOLS, 'cses_list.tsv')) as f:
        return [r for r in csv.DictReader(f, delimiter='\t')]


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='\n') as f:
        f.write(text)


GZIP_OVER = 64 * 1024


def write_test(d, name, text):
    """Write tests/<name>; files over 64 KB are stored gzipped as <name>.gz. Returns bytes on disk."""
    path = os.path.join(d, 'tests', name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = text.encode()
    if len(data) > GZIP_OVER:
        with open(path + '.gz', 'wb') as f:
            f.write(gzip.compress(data, 9, mtime=0))
        return os.path.getsize(path + '.gz')
    with open(path, 'wb') as f:
        f.write(data)
    return len(data)


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def editorial_md(src):
    """editorial.md + the editorial implementation -> solution.md text."""
    with open(os.path.join(src, 'editorial.md')) as f:
        text = f.read().strip()
    for name, lang in (('Editorial.py', 'python'), ('Editorial.cpp', 'cpp')):
        p = os.path.join(src, name)
        if os.path.exists(p):
            with open(p) as f:
                code = f.read().strip('\n')
            return f'{text}\n\n## Implementation\n\n```{lang}\n{code}\n```\n', name
    raise SystemExit(f'{src}: missing Editorial.py or Editorial.cpp')


def build_new(row, index):
    slug = row['slug']
    src = os.path.join(TOOLS, 'src', slug)
    m = load_module(os.path.join(src, 'problem.py'), f'p_{slug.replace("-", "_")}')
    d = os.path.join(ROOT, 'problems', slug)
    for sub in ('samples', 'tests'):
        shutil.rmtree(os.path.join(d, sub), ignore_errors=True)
    compare = getattr(m, 'COMPARE', 'tokens')
    meta = {
        'id': slug,
        'title': f"{index}. {getattr(m, 'TITLE', row['title'])}",
        'mode': 'stdio',
        'difficulty': getattr(m, 'DIFFICULTY', 'Medium'),
        'category': row['section'],
        'link': f"https://cses.fi/problemset/task/{row['cses_id']}",
        'timeLimitMs': getattr(m, 'TIME_LIMIT_MS', DEFAULT_TIME_LIMIT_MS),
        'compare': compare,
        'hints': list(getattr(m, 'HINTS', [])),
    }
    write(os.path.join(d, 'metadata.json'), json.dumps(meta, indent=2, ensure_ascii=False) + '\n')
    write(os.path.join(d, 'statement.md'), m.STATEMENT.strip() + '\n')
    sol_md, ed_name = editorial_md(src)
    write(os.path.join(d, 'solution.md'), sol_md)
    for f in os.listdir(d):  # drop stale editorial copies (language may change)
        if f.startswith('Solution.') and f != 'Solution.java':
            os.remove(os.path.join(d, f))
    shutil.copy(os.path.join(src, 'Solution.java'), os.path.join(d, 'Solution.java'))
    shutil.copy(os.path.join(src, ed_name), os.path.join(d, ed_name.replace('Editorial', 'Solution')))
    if compare == 'checker':
        shutil.copy(os.path.join(src, 'Checker.java'), os.path.join(d, 'Checker.java'))
    elif os.path.exists(os.path.join(d, 'Checker.java')):
        os.remove(os.path.join(d, 'Checker.java'))

    samples = list(m.SAMPLES)
    rng = random.Random(f'cses/{slug}')
    tests = [s[0] for s in samples] + list(m.gen(rng))
    solve = getattr(m, 'solve', None)
    if solve:
        outs = []
        for i, inp in enumerate(tests):
            t0 = time.time()
            outs.append(solve(inp))
            if time.time() - t0 > 20:
                print(f'  {slug}: solve() took {time.time() - t0:.0f}s on test {i + 1}')
    else:
        import refrun
        outs = refrun.run_java(os.path.join(src, 'Solution.java'), tests)
    if compare != 'checker':
        for i, (inp, out) in enumerate(samples):
            got = outs[i]
            ok = got.split() == out.split()
            if compare.startswith('float:'):
                from_floats = lambda s: [float(x) for x in s.split()]  # noqa: E731
                try:
                    a, b = from_floats(got), from_floats(out)
                    ok = len(a) == len(b) and all(abs(x - y) <= 1e-6 * max(1, abs(y)) for x, y in zip(a, b))
                except ValueError:
                    ok = False
            assert ok, f'{slug}: reference disagrees with sample {i + 1}:\n{got[:300]}\nvs\n{out[:300]}'
    for i, (inp, out) in enumerate(samples, 1):
        write(os.path.join(d, 'samples', f'{i:02d}.in'), inp)
        write(os.path.join(d, 'samples', f'{i:02d}.out'), out)
    total = 0
    for i, (inp, out) in enumerate(zip(tests, outs), 1):
        total += write_test(d, f'{i:02d}.in', inp) + write_test(d, f'{i:02d}.out', out)
    if total > 3_000_000:
        print(f'  WARNING {slug}: tests take {total / 1e6:.1f} MB on disk (budget 3 MB gzipped: '
              'one max-size test, the rest n <= 5e4)')
    return len(tests)


def build_legacy_intro(only):
    import defs_a
    import defs_b
    import defs_c
    probs = defs_a.PROBLEMS + defs_b.PROBLEMS + defs_c.PROBLEMS
    for i, p in enumerate(probs, 1):
        if only and p['slug'] not in only:
            continue
        p.setdefault('samples_as_tests', True)
        legacy_build_one(p, i)


def legacy_build_one(p, index):
    slug = p['slug']
    d = os.path.join(ROOT, 'problems', slug)
    for sub in ('samples', 'tests'):
        shutil.rmtree(os.path.join(d, sub), ignore_errors=True)
    meta = {
        'id': slug, 'title': f"{index}. {p['title']}", 'mode': 'stdio',
        'difficulty': p.get('difficulty', 'Easy'), 'category': 'introductory',
        'link': f"https://cses.fi/problemset/task/{p['cses']}",
        'timeLimitMs': p.get('timeLimitMs', DEFAULT_TIME_LIMIT_MS),
        'compare': 'checker' if p.get('checker') else 'tokens',
        'hints': p.get('hints', []),
    }
    write(os.path.join(d, 'metadata.json'), json.dumps(meta, indent=2, ensure_ascii=False) + '\n')
    write(os.path.join(d, 'statement.md'), p['statement'].strip() + '\n')
    for i, (inp, out) in enumerate(p['samples'], 1):
        write(os.path.join(d, 'samples', f'{i:02d}.in'), inp)
        write(os.path.join(d, 'samples', f'{i:02d}.out'), out)
    rng = random.Random(f'cses-introductory/{slug}')  # keep the published test data stable
    tests = [s[0] for s in p['samples']] + p['gen'](rng)
    for i, inp in enumerate(tests, 1):
        write_test(d, f'{i:02d}.in', inp)
        write_test(d, f'{i:02d}.out', p['solve'](inp))
    print(f'{slug}: {len(tests)} tests')


def write_course(rows):
    sections, names = [], {}
    for r in rows:
        if r['section'] in EXCLUDED_SECTIONS:
            continue
        if r['section'] not in names:
            sections.append(r['section'])
            names[r['section']] = []
        if os.path.exists(os.path.join(ROOT, 'problems', r['slug'], 'metadata.json')):
            names[r['section']].append(r['slug'])
    course = {
        'title': 'CSES Problem Set',
        'description': (
            'The [CSES Problem Set](https://cses.fi/problemset/) by Antti Laaksonen et al., used with credit (see LICENSE), as standard '
            'input/output problems: write a complete program that reads stdin and prints to stdout. '
            'Interactive problems are not included yet.'
        ),
        'category-order': [s for s in sections if names[s]],
        'problems-of-category': {s: names[s] for s in sections if names[s]},
    }
    write(os.path.join(ROOT, 'courses', 'cses', 'courseinfo.json'), json.dumps(course, indent=4) + '\n')


def main():
    only = set(sys.argv[1:])
    rows = problem_list()
    index_in_section = {}
    for r in rows:
        index_in_section.setdefault(r['section'], 0)
        index_in_section[r['section']] += 1
        r['index'] = index_in_section[r['section']]
    intro_only = {r['slug'] for r in rows if r['section'] == 'introductory'} & only
    if not only or intro_only:
        build_legacy_intro(intro_only)
    for r in rows:
        if r['section'] in ('introductory',) or r['section'] in EXCLUDED_SECTIONS:
            continue
        if only and r['slug'] not in only:
            continue
        if not os.path.exists(os.path.join(TOOLS, 'src', r['slug'], 'problem.py')):
            if only:
                print(f'{r["slug"]}: no tools/src/{r["slug"]}/problem.py yet')
            continue
        n = build_new(r, r['index'])
        print(f'{r["slug"]}: {n} tests')
    write_course(rows)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Build, install and verify CSES pack problems end to end via the cojudge CLI.

    python3 tools/verify.py <slug> [<slug> ...]
    python3 tools/verify.py --section sorting-and-searching
    options: --no-build  (skip build.py), --quiet

For each problem:
  1. build it (tools/build.py) and sync it into the installed plugin copy
     (~/cojudge/plugins/cses, or $COJUDGE_PLUGINS_DIR/cses);
  2. `cojudge run` (samples) and `cojudge submit` (official tests) with the
     Java reference Solution.java AND the editorial implementation
     (Solution.py / Solution.cpp);
  3. if tools/src/<slug>/Wrong.* exists, submit it and require a rejection;
  4. write tools/status/<slug>.json and print a summary line.

Judge access is serialised across concurrent workers with a file lock, so
parallel workers do not slow each other into false TLEs. A TLE is retried
once. Requires the dev server (PORT, default 5199) and DOCKER_HOST.
"""
import csv
import fcntl
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
REPO = os.path.dirname(os.path.dirname(ROOT))  # packs/cses -> repo root
CLI = os.path.join(REPO, 'bin', 'cojudge')
LOCK = '/tmp/cojudge-cses-judge.lock'
ENV = dict(os.environ)
ENV.setdefault('PORT', '5199')
ENV.setdefault('DOCKER_HOST', 'unix:///run/user/1000/podman/podman.sock')
ANSI = re.compile(r'\x1b\[[0-9;]*m')


def plugin_dir():
    base = os.environ.get('COJUDGE_PLUGINS_DIR') or os.path.join(os.path.expanduser('~'), 'cojudge', 'plugins')
    return os.path.join(base, 'cses')


def sync(slugs):
    dst = plugin_dir()
    if not os.path.isdir(dst):
        raise SystemExit(f'plugin not installed at {dst}: run `node bin/cojudge plugin install ./packs/cses` first')
    for s in slugs:
        shutil.rmtree(os.path.join(dst, 'problems', s), ignore_errors=True)
        shutil.copytree(os.path.join(ROOT, 'problems', s), os.path.join(dst, 'problems', s))
    shutil.rmtree(os.path.join(dst, 'courses'), ignore_errors=True)
    shutil.copytree(os.path.join(ROOT, 'courses'), os.path.join(dst, 'courses'))
    shutil.copy(os.path.join(ROOT, 'cojudge-plugin.json'), os.path.join(dst, 'cojudge-plugin.json'))


def cli(*args, timeout=900):
    with open(LOCK, 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        r = subprocess.run(['node', CLI, *args], cwd=REPO, env=ENV, capture_output=True, text=True, timeout=timeout)
    return ANSI.sub('', r.stdout + r.stderr)


def do_run(slug, path):
    out = cli('run', f'cses/{slug}', path)
    cases = out.count('TEST CASE')
    passed = out.count('VERDICT: PASS')
    ok = cases > 0 and passed == cases
    return {'ok': ok, 'passed': passed, 'cases': cases, 'tail': '' if ok else out[-1500:]}


def do_submit(slug, path, retry_tle=True):
    out = cli('submit', f'cses/{slug}', path)
    m = re.search(r'Summary: (\d+)/(\d+)', out)
    t = re.search(r'Time: ([\d.]+) ms', out)
    res = {
        'accepted': 'ACCEPTED' in out,
        'summary': m.group(0) if m else None,
        'timeMs': float(t.group(1)) if t else None,
        'tle': 'Time Limit Exceeded' in out,
    }
    if res['tle'] and retry_tle:
        time.sleep(2)
        return do_submit(slug, path, retry_tle=False)
    if not res['accepted']:
        res['tail'] = out[-2500:]
    return res


def editorial_file(d):
    for name in ('Solution.py', 'Solution.cpp'):
        if os.path.exists(os.path.join(d, name)):
            return name
    return None


def verify(slug, quiet=False):
    d = os.path.join(ROOT, 'problems', slug)
    status = {'slug': slug, 'when': time.strftime('%Y-%m-%d %H:%M:%S')}
    java = os.path.join(d, 'Solution.java')
    ed = editorial_file(d)
    status['java_run'] = do_run(slug, java)
    status['java_submit'] = do_submit(slug, java)
    if ed:
        status['editorial_lang'] = ed.split('.')[1]
        status['editorial_run'] = do_run(slug, os.path.join(d, ed))
        status['editorial_submit'] = do_submit(slug, os.path.join(d, ed))
    wrongs = sorted(glob.glob(os.path.join(TOOLS, 'src', slug, 'Wrong.*')))
    status['wrong'] = []
    for w in wrongs:
        r = do_submit(slug, w, retry_tle=False)
        status['wrong'].append({'file': os.path.basename(w), 'rejected': not r['accepted'], 'summary': r['summary']})
    status['ok'] = bool(
        status['java_run']['ok'] and status['java_submit']['accepted']
        and ed and status['editorial_run']['ok'] and status['editorial_submit']['accepted']
        and all(w['rejected'] for w in status['wrong'])
    )
    os.makedirs(os.path.join(TOOLS, 'status'), exist_ok=True)
    with open(os.path.join(TOOLS, 'status', f'{slug}.json'), 'w') as f:
        json.dump(status, f, indent=2)
    js, es = status['java_submit'], status.get('editorial_submit', {})
    line = (f"{'OK  ' if status['ok'] else 'FAIL'} {slug:34} java run {status['java_run']['passed']}/{status['java_run']['cases']} "
            f"submit {js.get('summary')} {js.get('timeMs')}ms | {status.get('editorial_lang', '-')} "
            f"run {status.get('editorial_run', {}).get('passed')}/{status.get('editorial_run', {}).get('cases')} "
            f"submit {es.get('summary')} {es.get('timeMs')}ms"
            + (f" | wrong rejected {sum(w['rejected'] for w in status['wrong'])}/{len(status['wrong'])}" if status['wrong'] else ''))
    print(line, flush=True)
    if not status['ok'] and not quiet:
        for k in ('java_run', 'java_submit', 'editorial_run', 'editorial_submit'):
            tail = status.get(k, {}).get('tail')
            if tail:
                print(f'  --- {k} ---\n' + '\n'.join('  ' + l for l in tail.strip().splitlines()[-25:]))
    return status['ok']


def main():
    args = sys.argv[1:]
    build = '--no-build' not in args
    quiet = '--quiet' in args
    args = [a for a in args if a not in ('--no-build', '--quiet')]
    slugs = []
    if args and args[0] == '--section':
        with open(os.path.join(TOOLS, 'cses_list.tsv')) as f:
            slugs = [r['slug'] for r in csv.DictReader(f, delimiter='\t') if r['section'] == args[1]]
        slugs = [s for s in slugs if os.path.exists(os.path.join(TOOLS, 'src', s, 'problem.py'))
                 or os.path.exists(os.path.join(ROOT, 'problems', s, 'metadata.json'))]
    else:
        slugs = args
    if not slugs:
        raise SystemExit(__doc__)
    if build:
        r = subprocess.run([sys.executable, '-I', os.path.join(TOOLS, 'build.py'), *slugs], cwd=ROOT, env=ENV)
        if r.returncode != 0:
            raise SystemExit('build failed')
    sync(slugs)
    ok = sum(verify(s, quiet) for s in slugs)
    print(f'\n{ok}/{len(slugs)} verified')
    sys.exit(0 if ok == len(slugs) else 1)


if __name__ == '__main__':
    main()

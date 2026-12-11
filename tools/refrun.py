"""Run a Java reference solution on many inputs inside the Java runtime image.

Used by build.py for problems without a Python solve(). Needs the docker CLI
(DOCKER_HOST may point at a podman socket) and the alpine/java:22-jdk image.
"""
import os
import shutil
import subprocess
import tempfile

IMAGE = 'alpine/java:22-jdk'


def run_java(java_path, inputs, timeout_per_test=60):
    work = tempfile.mkdtemp(prefix='cses-ref-')
    try:
        os.makedirs(os.path.join(work, 'in'))
        os.makedirs(os.path.join(work, 'out'))
        shutil.copy(java_path, os.path.join(work, 'Main.java'))
        for i, inp in enumerate(inputs, 1):
            with open(os.path.join(work, 'in', f'{i:03d}.in'), 'w', newline='\n') as f:
                f.write(inp)
        script = (
            'cd /w && javac -nowarn Main.java 2>&1 && '
            'for f in in/*.in; do b=$(basename $f .in); '
            f'timeout {timeout_per_test} java Main < $f > out/$b.out 2> out/$b.err '
            '|| { echo "reference failed on $b (exit $?)"; head -c 2000 out/$b.err; exit 1; }; done'
        )
        env = dict(os.environ)
        env.setdefault('DOCKER_HOST', 'unix:///run/user/1000/podman/podman.sock')
        r = subprocess.run(
            ['docker', 'run', '--rm', '-v', f'{work}:/w:Z', IMAGE, 'sh', '-c', script],
            capture_output=True, text=True, env=env, timeout=timeout_per_test * len(inputs) + 120,
        )
        if r.returncode != 0:
            raise SystemExit(f'{java_path}: reference run failed:\n{r.stdout}\n{r.stderr}')
        outs = []
        for i in range(1, len(inputs) + 1):
            with open(os.path.join(work, 'out', f'{i:03d}.out')) as f:
                outs.append(f.read())
        return outs
    finally:
        shutil.rmtree(work, ignore_errors=True)

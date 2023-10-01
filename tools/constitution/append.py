"""Correction: give sections 15, 145, 158, 164 and 165 of the Constitution their own files.

Run from the repository root, with standard-library Python 3.10 or later (plus git):

    python -X utf8 tools/constitution/append.py            # write the files
    python -X utf8 tools/constitution/append.py --commit   # ... and commit them on HEAD

constitution/ holds the Constitution of Tuvalu as set out in the Constitution of Tuvalu Act 2023 (commit 26d57d8),
read from the text layer of FAOLEX's copy (SOURCE, sha256 recorded in that commit). In that copy the headings
of sections 15, 145, 158, 164 and 165 begin a new section as the others do, but when the files were cut these
five stayed inside the section before them: section-014.md also held section 15, section-144.md section 145,
section-157.md section 158 and section-163.md sections 164 and 165.

What it does: reads those four files from HEAD and cuts each at the line that starts the next section ("15",
"145 Appointments subject to approval, etc.", "158 Application of Division 4", "164 Interpretation of Division 5",
"165 Application of Division 5"), writing section-015.md, section-145.md, section-158.md, section-164.md and
section-165.md. No line changes; it checks that the new files, read in order, are the old ones line for line.
--commit: one commit, authored as commit 26d57d8 was (noon Pacific/Funafuti on 2023-10-01), Kind: correction;
committer Lexifina, dated now, never earlier than HEAD's committer date.
"""
import argparse
import datetime as dt
import os
import re
import subprocess
import sys

CUTS = {'014': ['015'], '144': ['145'], '157': ['158'], '163': ['164', '165']}
SOURCE = 'https://faolex.fao.org/docs/pdf/tuv127524.pdf'
SUPERSEDES = '26d57d8'


def git(*a, env=None) -> str:
    return subprocess.run(['git', *a], check=True, capture_output=True, env=env).stdout.decode('utf-8')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    written = []
    for old, news in CUTS.items():
        lines = git('show', f'HEAD:constitution/section-{old}.md').split('\n')
        starts = []
        for new in news:
            hits = [i for i, ln in enumerate(lines) if re.fullmatch(rf'{int(new)}( .+)?', ln.strip())]
            if len(hits) != 1:
                sys.exit(f'section-{old}.md: {len(hits)} lines start section {int(new)}')
            starts.append(hits[0])
        bounds = [0] + starts + [len(lines)]
        parts = [lines[b:e] for b, e in zip(bounds, bounds[1:])]
        if sum(parts, []) != lines:
            sys.exit(f'section-{old}.md: the cut lost lines')
        for num, part in zip([old] + news, parts):
            text = '\n'.join(part).rstrip('\n') + '\n'
            path = f'constitution/section-{num}.md'
            os.makedirs('constitution', exist_ok=True)
            with open(path, 'w', encoding='utf-8', newline='\n') as f:
                f.write(text)
            written.append(path)
    print(f'{len(written)} files written from {len(CUTS)}; no line changed')
    if a.commit:
        now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        when = max(now, dt.datetime.fromisoformat(git('log', '-1', '--format=%cI').strip()) + dt.timedelta(seconds=1))
        sup = git('rev-parse', SUPERSEDES).strip()
        env = dict(os.environ, GIT_AUTHOR_NAME='Constitution of Tuvalu Act 2023',
                   GIT_AUTHOR_EMAIL='constitution-of-tuvalu-act-2023@lexifina.invalid',
                   GIT_AUTHOR_DATE='2023-10-01T12:00:00+12:00', GIT_COMMITTER_DATE=when.isoformat())
        git('add', '--sparse', *written, 'tools/constitution/append.py')
        msg = ('Correction: Constitution of Tuvalu, sections 15, 145, 158, 164 and 165 in their own files\n\n'
               'The five sections were cut into the file of the section before them (section-014.md, -144.md,\n'
               '-157.md, -163.md), though the source heads each as a section. Each now has its own file; no\n'
               'line of the text changes.\n\n'
               'tools/constitution/append.py recreates this commit.\n\n'
               'Kind: correction\nKind: constitution\nIn-force: 2023-10-01\n'
               'Corrects: constitution 2023-10-01..\n'
               f'Supersedes: {sup}\n'
               'Reason: section headings not split; five sections merged into the ones before\n'
               'Act-path: constitution\n'
               'Files: ' + ' '.join(sorted(set(written))) + '\n'
               f'Source: {SOURCE}\n')
        git('-c', 'user.name=Lexifina', '-c', 'user.email=tuvalu-law@lexifina.com', 'commit', '-q', '-m', msg,
            env=env)
        print(git('log', '-1', '--format=%H').strip())


if __name__ == '__main__':
    main()

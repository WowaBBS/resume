#!/usr/bin/env python3
"""Decide whether CI has to rebuild the PDFs.

PDF depends on the resume sources and on the build tools. If a push changed
those but did not touch cv/*.pdf, the author forgot to run `publish.py` locally
(or edited through the GitHub web UI) and CI must rebuild. If the push already
contains fresh PDFs, CI does nothing: no second "build: regenerate" commit.

Usage:
    python tools/should_rebuild.py --before <sha> --after <sha>
    python tools/should_rebuild.py --files "resume/ru/02_summary.md,tools/build_resume.py"

Prints "true" or "false" as the last line and, with --github-output <path>,
appends `rebuild=<value>` in the format GitHub Actions expects.
"""
import argparse
import subprocess
import sys

SOURCE_PREFIXES = ('resume/', 'tools/')
PDF_PREFIX = 'cv/'
PDF_SUFFIX = '.pdf'


def changed_files(before, after):
    proc = subprocess.run(
        ['git', 'diff', '--name-only', before, after],
        capture_output=True, text=True, encoding='utf-8', errors='replace',
    )
    if proc.returncode != 0:
        return None
    return [line.strip() for line in proc.stdout.splitlines() if line.strip()]


def decide(files):
    sources = [f for f in files if f.startswith(SOURCE_PREFIXES)]
    pdfs = [f for f in files if f.startswith(PDF_PREFIX) and f.endswith(PDF_SUFFIX)]
    if sources and not pdfs:
        return True, f'sources changed ({len(sources)} files) and no pdf: rebuild'
    if sources and pdfs:
        return False, 'sources and pdfs changed together: pdfs are fresh, nothing to do'
    if pdfs:
        return False, 'only pdfs changed: nothing to do'
    return False, 'sources untouched: nothing to do'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--before')
    parser.add_argument('--after')
    parser.add_argument('--files', help='comma-separated list, for local checks')
    parser.add_argument('--github-output', help='append rebuild=<value> to this file')
    args = parser.parse_args(argv)

    if args.files is not None:
        files = [f.strip() for f in args.files.split(',') if f.strip()]
    elif args.before and args.after:
        files = changed_files(args.before, args.after)
        if files is None:
            print('cannot diff the given commits: rebuild to be safe')
            files = ['resume/unknown']
    else:
        print('need --files or --before/--after', file=sys.stderr)
        return 2

    rebuild, reason = decide(files)
    value = 'true' if rebuild else 'false'
    print(f'files changed: {len(files)}')
    print(reason)
    print(value)

    if args.github_output:
        with open(args.github_output, 'a', encoding='utf-8') as fh:
            fh.write(f'rebuild={value}\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())

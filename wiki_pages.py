"""Shared page enumeration for the wiki validators (M-18).

Every validator iterates the same set of tracked pages; enumerating them in one
place with NUL-delimited parsing means a filename with whitespace cannot split
into phantom paths and silently drop a page from validation.
"""
import subprocess


def pages(exclude=()):
    """Wiki pages as a sorted list, NUL-safe against any filename.

    Tracked or newly written and unstaged, minus gitignored artifacts — the
    one enumeration semantics all validators share (see README, Layout notes).
    """
    out = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others',
                          '--exclude-standard', '--', '*.md'],
                         capture_output=True, check=True).stdout
    names = {p.decode() for p in out.split(b'\0') if p}
    return sorted(n for n in names if n not in exclude)

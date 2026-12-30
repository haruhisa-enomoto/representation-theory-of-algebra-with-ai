"""Repo-root discovery for the subcat package.

Find the root by walking up to the directory containing .git rather than
counting path components, so the package survives layout changes.
"""

from __future__ import annotations

from pathlib import Path


def find_repo_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / ".git").exists():
            return parent
    # fallback for a non-git checkout: lib/python/subcat/paths.py -> repo root
    return here.parents[3]


REPO_ROOT = find_repo_root()

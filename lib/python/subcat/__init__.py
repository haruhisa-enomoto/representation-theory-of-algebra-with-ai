"""Shared research library for the subcat-research repo.

Modules keep their historical names from scripts/python/ (pre-2026-07-reset)
so provenance citations stay recognizable. Import as::

    from subcat import qpa_pipeline_lib
    from subcat.nonsb_op_test import op_cfg

CLI entry points run as modules, e.g.::

    uv run python -m subcat.minimal_monomial_counterexample_search_long_relations --help
"""

from .paths import REPO_ROOT

__all__ = ["REPO_ROOT"]

"""Regression tests for nonsb_op_test.profiles.

The 2026-07-12 fix: rule_profile/rust_rule_profile were defined inside the
`if want_sub:` block, so every want_sub=False call (the op-algebra leg of
run_case) died with UnboundLocalError before reaching the profiler.  These
tests exercise both legs with a canned GAP transcript and no Rust binary, so
they need neither GAP nor cargo: the fixed code must reach the explicit
"rust profile unavailable" error (or succeed), never UnboundLocalError.
"""
from __future__ import annotations

from pathlib import Path

import subcat.nonsb_op_test as engine

# One simple module over the semisimple one-vertex algebra: Hom(S,S) = k.
CANNED_GAP_OUTPUT = "NMOD 1\nIMG 1 1 1\nDIMS 1\n"

CFG = {"vertices": ["v"], "arrows": [], "mono": [], "bi": []}


def _patch(monkeypatch):
    monkeypatch.setattr(engine, "run_gap_program", lambda prog, timeout: (0, CANNED_GAP_OUTPUT))
    monkeypatch.setattr(engine, "RUST_PROFILE_BIN", Path("/nonexistent/op_profile"))


def test_profiles_want_sub_false_does_not_raise(monkeypatch):
    _patch(monkeypatch)
    pq, ps, err = engine.profiles(CFG, want_sub=False, timeout=5)
    assert pq is None and ps is None
    assert "rust profile unavailable" in err


def test_profiles_want_sub_true_same_error_path(monkeypatch):
    _patch(monkeypatch)
    pq, ps, err = engine.profiles(CFG, want_sub=True, timeout=5)
    assert pq is None and ps is None
    assert "rust profile unavailable" in err


def test_run_gap_program_timeout_with_bytes_output(monkeypatch):
    """2026-07-12 fix: TimeoutExpired carries bytes stdout even in text mode;
    the handler crashed with 'can't concat str to bytes' and killed sweeps."""
    import subprocess

    import subcat.qpa_pipeline_lib as pipeline

    def fake_run(*args, **kwargs):
        raise subprocess.TimeoutExpired(
            cmd="gap", timeout=1, output=b"partial bytes", stderr=None
        )

    monkeypatch.setattr(pipeline.subprocess, "run", fake_run)
    status, out = pipeline.run_gap_program('Print("x");', 1)
    assert status == "timeout"
    assert "partial bytes" in out

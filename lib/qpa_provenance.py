"""Identify the installed QPA binding without restricting its build revision."""

from __future__ import annotations

from importlib import metadata
from pathlib import Path
from types import ModuleType


QPA_DISTRIBUTION = "qpa-rust"


class QpaProvenanceError(RuntimeError):
    """The loaded QPA package is not the installed qpa-rust distribution."""


def installed_package_root() -> Path:
    """Return the `qpa` package directory of the installed distribution."""
    try:
        distribution = metadata.distribution(QPA_DISTRIBUTION)
    except metadata.PackageNotFoundError as error:
        raise QpaProvenanceError(f"{QPA_DISTRIBUTION} is not installed") from error
    return Path(distribution.locate_file("qpa")).resolve()


def verify_qpa_engine(qpa_module: ModuleType) -> str:
    """Check the package origin and report its optional build revision.

    Revisions are metadata only. Runtime smoke checks and certificate contents
    determine compatibility; the pinned package version identifies the engine.
    """
    module_file = getattr(qpa_module, "__file__", None)
    if not isinstance(module_file, str):
        raise QpaProvenanceError("loaded qpa package has no source path")
    package_root = installed_package_root()
    try:
        source_matches = Path(module_file).resolve().parent.samefile(package_root)
    except OSError as error:
        raise QpaProvenanceError(
            f"cannot identify loaded qpa package source: {error}"
        ) from error
    if not source_matches:
        raise QpaProvenanceError(
            f"loaded qpa package does not come from the installed {QPA_DISTRIBUTION}"
        )
    installed = getattr(qpa_module, "PORT_GIT_COMMIT", None)
    return installed if isinstance(installed, str) and installed else "unknown"

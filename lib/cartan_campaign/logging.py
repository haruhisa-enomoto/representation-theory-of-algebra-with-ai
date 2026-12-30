"""File logging for the human-facing Cartan campaign CLI."""

from __future__ import annotations

import sys
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator, Protocol

from loguru import logger


DEFAULT_LOG_RELATIVE_PATH = Path("logs/hunt.log")


class CampaignLogger(Protocol):
    def info(self, message: str, *args: object) -> None: ...

    def warning(self, message: str, *args: object) -> None: ...

    def error(self, message: str, *args: object) -> None: ...

    def exception(self, message: str, *args: object) -> None: ...


@contextmanager
def campaign_file_logger(
    path: Path,
) -> Iterator[CampaignLogger | None]:
    """Append one CLI invocation to a rotating Loguru file sink."""

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        logger.remove()
        sink = logger.add(
            path,
            level="INFO",
            format=(
                "{time:YYYY-MM-DD HH:mm:ss.SSS} | {level:<8} | "
                "{message}"
            ),
            rotation="50 MB",
            retention="30 days",
            compression="gz",
            encoding="utf-8",
            enqueue=False,
            backtrace=False,
            diagnose=False,
        )
    except (OSError, ValueError) as error:
        print(
            f"Warning: file logging is unavailable at {path}: {error}",
            file=sys.stderr,
            flush=True,
        )
        yield None
        return
    bound = logger.bind(component="cartan-campaign")
    try:
        yield bound
    finally:
        logger.remove(sink)

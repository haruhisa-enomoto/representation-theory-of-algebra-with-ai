"""Terminal and log progress rendering for the Cartan campaign."""

from __future__ import annotations

import math
import sys
import threading
import time
from typing import IO, Callable, Literal

from tqdm import tqdm


ProgressMode = Literal["auto", "tqdm", "plain", "off"]
ProgressEvent = dict[str, object]
ProgressCallback = Callable[[ProgressEvent], None]


class CampaignProgress:
    """Render structured campaign events without contaminating JSON stdout."""

    def __init__(
        self,
        *,
        mode: ProgressMode = "auto",
        interval: float = 30.0,
        stream: IO[str] | None = None,
        log: Callable[[str], None] | None = None,
    ) -> None:
        if not math.isfinite(interval) or interval <= 0:
            raise ValueError("progress interval must be positive and finite")
        self.stream = stream or sys.stderr
        if mode == "auto":
            mode = "tqdm" if self.stream.isatty() else "plain"
        self.mode: ProgressMode = mode
        self.interval = float(interval)
        self._log = log
        self._lock = threading.RLock()
        self._closed = False
        self._profile_bar = None
        self._stage_bar = None
        self._operation_bar = None
        self._dimension = None
        self._profile = None
        self._stage = None
        self._operation = None
        self._current = None
        self._total = None
        self._detail = None
        self._started = time.monotonic()
        self._last_plain = 0.0
        self._last_log = 0.0
        self._stop = threading.Event()
        self._heartbeat = None
        if self.mode in {"plain", "tqdm"} or self._log is not None:
            self._heartbeat = threading.Thread(
                target=self._heartbeat_loop,
                name="cartan-progress-heartbeat",
                daemon=True,
            )
            self._heartbeat.start()

    def __enter__(self) -> CampaignProgress:
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    def __call__(self, event: ProgressEvent) -> None:
        with self._lock:
            if self._closed:
                return
            kind = event.get("kind")
            if kind == "message":
                text = str(event.get("text", ""))
                self._record(text)
                if self.mode != "off":
                    self._message(text)
            elif kind == "dimension":
                self._start_dimension(event)
            elif kind == "profile-start":
                self._start_profile(event)
            elif kind == "stage":
                self._update_stage(event)
            elif kind == "profile-complete":
                self._complete_profile(event)
            elif kind == "dimension-complete":
                self._complete_dimension(event)
            elif kind == "checkpoint-audit-start":
                self._start_checkpoint_audit(event)
            elif kind == "checkpoint-audit-progress":
                self._update_checkpoint_audit(event)
            elif kind == "checkpoint-audit-complete":
                self._complete_checkpoint_audit(event)
            elif kind == "operation-start":
                self._start_operation(event)
            elif kind == "operation-complete":
                self._complete_operation(event)
            elif kind == "campaign-complete":
                self._record(
                    "campaign complete: "
                    f"{event.get('outcome', 'finished')}"
                )
                self.close()

    def close(self) -> None:
        with self._lock:
            if self._closed:
                return
            self._closed = True
            self._stop.set()
            self._close_operation_bar()
            self._close_stage_bar()
            self._close_profile_bar()
        heartbeat = self._heartbeat
        if heartbeat is not None and heartbeat is not threading.current_thread():
            heartbeat.join(timeout=min(1.0, self.interval))

    def _heartbeat_loop(self) -> None:
        refresh = min(5.0, self.interval)
        while not self._stop.wait(refresh):
            with self._lock:
                if self._closed:
                    return
                if self.mode == "tqdm":
                    if self._operation_bar is not None:
                        self._operation_bar.refresh()
                    if self._stage_bar is not None:
                        self._stage_bar.refresh()
                    if self._profile_bar is not None:
                        self._profile_bar.refresh()
                elif (
                    self.mode == "plain"
                    and (
                        self._profile is not None
                        or self._operation is not None
                    )
                    and time.monotonic() - self._last_plain >= self.interval
                ):
                    self._plain(self._snapshot(prefix="heartbeat"))
                if (
                    self._log is not None
                    and (
                        self._profile is not None
                        or self._operation is not None
                    )
                    and time.monotonic() - self._last_log >= self.interval
                ):
                    self._record(self._snapshot(prefix="heartbeat"))

    def _message(self, text: str) -> None:
        if self.mode == "tqdm":
            tqdm.write(text, file=self.stream)
        else:
            self._plain(text)

    def _start_dimension(self, event: ProgressEvent) -> None:
        self._close_operation_bar()
        self._close_stage_bar()
        self._close_profile_bar()
        self._dimension = event.get("dimension")
        total = _optional_int(event.get("total"))
        initial = _optional_int(event.get("initial")) or 0
        self._record(
            f"D={self._dimension}: profile scan starting at "
            f"{initial}/{total}"
        )
        if self.mode == "tqdm":
            self._profile_bar = tqdm(
                total=total,
                initial=initial,
                desc=f"D={self._dimension} profiles",
                unit="profile",
                dynamic_ncols=True,
                leave=True,
                position=0,
                file=self.stream,
            )
        elif self.mode == "plain":
            self._plain(
                f"D={self._dimension}: {initial}/{total} profiles already complete"
            )

    def _start_profile(self, event: ProgressEvent) -> None:
        self._profile = str(event.get("profile", "profile"))
        self._stage = "starting"
        self._current = None
        self._total = None
        self._detail = None
        ordinal = _optional_int(event.get("ordinal"))
        total = _optional_int(event.get("total"))
        self._record(
            f"D={self._dimension} profile {ordinal}/{total} "
            f"{self._profile}: start"
        )
        if self.mode == "tqdm":
            self._close_stage_bar()
            self._stage_bar = tqdm(
                total=None,
                desc=f"{self._profile}: starting",
                unit="item",
                dynamic_ncols=True,
                leave=False,
                position=1,
                file=self.stream,
            )
            if self._profile_bar is not None:
                self._profile_bar.set_postfix_str(self._profile, refresh=True)
        elif self.mode == "plain":
            self._plain(
                f"D={self._dimension} profile {ordinal}/{total} {self._profile}: start"
            )

    def _update_stage(self, event: ProgressEvent) -> None:
        stage = str(event.get("stage", "working"))
        current = _optional_int(event.get("current"))
        total = _optional_int(event.get("total"))
        detail = event.get("detail")
        detail_text = None if detail is None else str(detail)
        stage_restarted = (
            stage == self._stage
            and current == 0
            and self._current not in {None, 0}
        )
        stage_changed = (
            stage != self._stage
            or total != self._total
            or stage_restarted
        )
        stage_completed = (
            current is not None
            and total is not None
            and current == total
            and (
                current != self._current
                or total != self._total
                or detail_text != self._detail
            )
        )
        announce = stage_changed or stage_completed
        self._stage = stage
        self._current = current
        self._total = total
        self._detail = detail_text
        if announce:
            self._record(self._snapshot(prefix="stage"))
        if self.mode == "tqdm":
            if self._stage_bar is None:
                self._stage_bar = tqdm(
                    total=total,
                    desc=f"{self._profile}: {stage}",
                    unit="item",
                    dynamic_ncols=True,
                    leave=False,
                    position=1,
                    file=self.stream,
                )
            elif stage_changed:
                self._close_stage_bar()
                self._stage_bar = tqdm(
                    total=total,
                    desc=f"{self._profile}: {stage}",
                    unit="item",
                    dynamic_ncols=True,
                    leave=False,
                    position=1,
                    file=self.stream,
                )
            if current is not None:
                delta = current - self._stage_bar.n
                if delta >= 0:
                    self._stage_bar.update(delta)
                else:
                    self._stage_bar.n = current
            if detail_text:
                self._stage_bar.set_postfix_str(detail_text, refresh=False)
            self._stage_bar.refresh()
        elif self.mode == "plain" and announce:
            self._plain(self._snapshot(prefix="stage"))

    def _complete_profile(self, event: ProgressEvent) -> None:
        outcome = str(event.get("outcome", "finished"))
        seconds = event.get("seconds")
        self._close_stage_bar()
        duration = (
            ""
            if not isinstance(seconds, (int, float))
            else f" in {float(seconds):.1f}s"
        )
        self._record(f"{self._profile}: {outcome}{duration}")
        if self.mode == "tqdm":
            if self._profile_bar is not None:
                self._profile_bar.update(1)
                self._profile_bar.set_postfix_str(
                    f"{self._profile}: {outcome}",
                    refresh=True,
                )
        elif self.mode == "plain":
            self._plain(f"{self._profile}: {outcome}{duration}")
        self._profile = None
        self._stage = None
        self._current = None
        self._total = None
        self._detail = None

    def _complete_dimension(self, event: ProgressEvent) -> None:
        outcome = str(event.get("outcome", "finished"))
        self._record(f"D={self._dimension}: {outcome}")
        if self.mode == "plain":
            self._plain(f"D={self._dimension}: {outcome}")
        self._close_stage_bar()
        self._close_profile_bar()
        self._dimension = None

    def _start_checkpoint_audit(self, event: ProgressEvent) -> None:
        self._close_operation_bar()
        self._operation = "checkpoint audit"
        self._dimension = event.get("dimension")
        self._current = 0
        self._total = _optional_int(event.get("total"))
        self._detail = None
        self._record(
            f"D={self._dimension}: deep checkpoint audit started "
            f"(0/{self._total})"
        )
        if self.mode == "tqdm":
            self._operation_bar = tqdm(
                total=self._total,
                desc=f"D={self._dimension} checkpoint audit",
                unit="profile",
                dynamic_ncols=True,
                leave=True,
                position=0,
                file=self.stream,
            )
        elif self.mode == "plain":
            self._plain(
                f"D={self._dimension}: deeply validating "
                f"{self._total} profile checkpoints"
            )

    def _update_checkpoint_audit(self, event: ProgressEvent) -> None:
        current = _optional_int(event.get("current"))
        if current is None:
            return
        self._current = current
        if self.mode == "tqdm" and self._operation_bar is not None:
            delta = current - self._operation_bar.n
            if delta >= 0:
                self._operation_bar.update(delta)
            else:
                self._operation_bar.n = current
            self._operation_bar.refresh()

    def _complete_checkpoint_audit(self, event: ProgressEvent) -> None:
        if self._total is not None:
            self._current = self._total
        self._record(
            f"D={self._dimension}: deep checkpoint audit complete"
        )
        if self.mode == "plain":
            self._plain(
                f"D={self._dimension}: deep checkpoint audit complete"
            )
        self._close_operation_bar()
        self._operation = None
        self._current = None
        self._total = None
        self._detail = None

    def _start_operation(self, event: ProgressEvent) -> None:
        self._close_operation_bar()
        self._dimension = event.get("dimension")
        self._operation = str(event.get("operation", "preparing"))
        self._current = None
        self._total = None
        self._detail = None
        self._record(f"D={self._dimension}: {self._operation} started")
        if self.mode == "tqdm":
            self._operation_bar = tqdm(
                total=None,
                desc=f"D={self._dimension} {self._operation}",
                unit="item",
                dynamic_ncols=True,
                leave=False,
                position=0,
                file=self.stream,
            )
        elif self.mode == "plain":
            self._plain(f"D={self._dimension}: {self._operation}")

    def _complete_operation(self, event: ProgressEvent) -> None:
        detail = event.get("detail")
        suffix = "" if detail is None else f" ({detail})"
        self._record(
            f"D={self._dimension}: {self._operation} complete{suffix}"
        )
        if self.mode == "plain":
            self._plain(
                f"D={self._dimension}: {self._operation} complete{suffix}"
            )
        self._close_operation_bar()
        self._operation = None
        self._current = None
        self._total = None
        self._detail = None

    def _snapshot(self, *, prefix: str) -> str:
        elapsed = time.monotonic() - self._started
        count = ""
        if self._current is not None:
            count = f" {self._current}"
            if self._total is not None:
                count += f"/{self._total}"
        detail = f" [{self._detail}]" if self._detail else ""
        activity = self._profile or self._operation or ""
        return (
            f"{prefix}: D={self._dimension} {activity} "
            f"{self._stage or 'working'}{count}{detail}; elapsed {elapsed:.0f}s"
        ).strip()

    def _record(self, text: str) -> None:
        if self._log is None:
            return
        self._log(text)
        self._last_log = time.monotonic()

    def _plain(self, text: str) -> None:
        print(text, file=self.stream, flush=True)
        self._last_plain = time.monotonic()

    def _close_stage_bar(self) -> None:
        if self._stage_bar is not None:
            self._stage_bar.close()
            self._stage_bar = None

    def _close_profile_bar(self) -> None:
        if self._profile_bar is not None:
            self._profile_bar.close()
            self._profile_bar = None

    def _close_operation_bar(self) -> None:
        if self._operation_bar is not None:
            self._operation_bar.close()
            self._operation_bar = None


def _optional_int(value: object) -> int | None:
    if isinstance(value, int) and not isinstance(value, bool):
        return value
    return None

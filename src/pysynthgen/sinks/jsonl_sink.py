"""JSON Lines sink — one independent JSON object per line."""

from __future__ import annotations

import json
from pathlib import Path
from typing import IO

from pysynthgen.sinks.base import BaseSink, Row
from pysynthgen.sinks.json_sink import _json_default


class JsonlSink(BaseSink):
    """Write each row immediately, without accumulating batches or an enclosing array."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self._file: IO[str] | None = None

    def write_batch(self, rows: list[Row]) -> None:
        if not rows:
            return
        if self._file is None:
            self._file = self.path.open("w", encoding="utf-8", newline="\n")
        for row in rows:
            self._file.write(json.dumps(row, default=_json_default, allow_nan=False))
            self._file.write("\n")

    def finalize(self) -> str:
        if self._file is None:
            self.path.write_text("", encoding="utf-8")
        else:
            self._file.close()
            self._file = None
        return str(self.path)

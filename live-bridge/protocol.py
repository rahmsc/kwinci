"""Local bridge into Ableton Live.

The companion talks to a helper on the same machine.
The production protocol is not published.
"""

from __future__ import annotations

from typing import Protocol


class LiveBridge(Protocol):
    def read_session(self) -> dict:
        """Return a coarse view of the open Set."""

    def apply(self, action: str, payload: dict) -> dict:
        """Run one validated action and return a receipt payload."""

"""Validated action layer.

The language model never talks to Ableton Live directly.
Each action has a schema, a Live-side effect, and a receipt.

The production registry is not published.
"""

from __future__ import annotations

from typing import Protocol


class LiveBridge(Protocol):
    def apply(self, action: str, payload: dict) -> dict: ...


class Action(Protocol):
    name: str

    def validate(self, payload: dict) -> None: ...

    def execute(self, bridge: LiveBridge, payload: dict) -> dict: ...

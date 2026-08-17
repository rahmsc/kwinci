"""Illustrative production loop. The production graph is not in this snapshot."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Turn:
    message: str
    mode: str  # "learn" | "act"


@dataclass(frozen=True)
class Receipt:
    summary: str
    changed: tuple[str, ...]


def handle_turn(turn: Turn) -> Receipt:
    """Classify, plan, execute validated actions, then return a receipt.

    Production implementations of each step stay private.
    """
    raise NotImplementedError(
        "Snapshot only — the production agent is not published."
    )

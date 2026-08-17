"""Receipt narration stub.

Kwinci reports what it can verify from the action receipts.
It does not invent changes that were not executed.
"""

from __future__ import annotations


def narrate(receipts: list[dict]) -> str:
    if not receipts:
        return "Nothing changed in the Set."
    return "Applied supported changes. See the receipt for what landed."

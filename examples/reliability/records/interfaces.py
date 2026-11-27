from dataclasses import dataclass


@dataclass
class LedgerRow:
    amount_minor: int
    is_posted: bool

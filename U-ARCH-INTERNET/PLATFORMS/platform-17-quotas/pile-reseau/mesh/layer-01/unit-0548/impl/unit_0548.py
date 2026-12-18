from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0548Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0548Result:
    if not key:
        raise ValueError("E_UNIT_0548_INVALID")
    if not value:
        raise ValueError("E_UNIT_0548_INVALID")
    return Unit0548Result(key=key, value=value)

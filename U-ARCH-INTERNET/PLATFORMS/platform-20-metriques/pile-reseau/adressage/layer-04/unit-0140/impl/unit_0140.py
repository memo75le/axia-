from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0140Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0140Result:
    if not key:
        raise ValueError("E_UNIT_0140_INVALID")
    if not value:
        raise ValueError("E_UNIT_0140_INVALID")
    return Unit0140Result(key=key, value=value)

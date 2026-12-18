from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0042Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0042Result:
    if not key:
        raise ValueError("E_UNIT_0042_INVALID")
    if not value:
        raise ValueError("E_UNIT_0042_INVALID")
    return Unit0042Result(key=key, value=value)

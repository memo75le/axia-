from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0133Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0133Result:
    if not key:
        raise ValueError("E_UNIT_0133_INVALID")
    if not value:
        raise ValueError("E_UNIT_0133_INVALID")
    return Unit0133Result(key=key, value=value)

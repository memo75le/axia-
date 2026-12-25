from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0101Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0101Result:
    if not key:
        raise ValueError("E_UNIT_0101_INVALID")
    if not value:
        raise ValueError("E_UNIT_0101_INVALID")
    return Unit0101Result(key=key, value=value)

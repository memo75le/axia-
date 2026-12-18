from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0920Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0920Result:
    if not key:
        raise ValueError("E_UNIT_0920_INVALID")
    if not value:
        raise ValueError("E_UNIT_0920_INVALID")
    return Unit0920Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0522Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0522Result:
    if not key:
        raise ValueError("E_UNIT_0522_INVALID")
    if not value:
        raise ValueError("E_UNIT_0522_INVALID")
    return Unit0522Result(key=key, value=value)

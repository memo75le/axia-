from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0474Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0474Result:
    if not key:
        raise ValueError("E_UNIT_0474_INVALID")
    if not value:
        raise ValueError("E_UNIT_0474_INVALID")
    return Unit0474Result(key=key, value=value)

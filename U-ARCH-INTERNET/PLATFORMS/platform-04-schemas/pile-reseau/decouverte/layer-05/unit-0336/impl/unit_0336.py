from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0336Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0336Result:
    if not key:
        raise ValueError("E_UNIT_0336_INVALID")
    if not value:
        raise ValueError("E_UNIT_0336_INVALID")
    return Unit0336Result(key=key, value=value)

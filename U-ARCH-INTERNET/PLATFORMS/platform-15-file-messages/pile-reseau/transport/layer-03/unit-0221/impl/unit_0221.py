from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0221Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0221Result:
    if not key:
        raise ValueError("E_UNIT_0221_INVALID")
    if not value:
        raise ValueError("E_UNIT_0221_INVALID")
    return Unit0221Result(key=key, value=value)

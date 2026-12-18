from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0040Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0040Result:
    if not key:
        raise ValueError("E_UNIT_0040_INVALID")
    if not value:
        raise ValueError("E_UNIT_0040_INVALID")
    return Unit0040Result(key=key, value=value)

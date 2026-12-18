from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0201Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0201Result:
    if not key:
        raise ValueError("E_UNIT_0201_INVALID")
    if not value:
        raise ValueError("E_UNIT_0201_INVALID")
    return Unit0201Result(key=key, value=value)

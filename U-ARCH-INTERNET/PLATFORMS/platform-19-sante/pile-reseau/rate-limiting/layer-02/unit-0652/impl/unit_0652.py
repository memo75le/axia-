from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0652Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0652Result:
    if not key:
        raise ValueError("E_UNIT_0652_INVALID")
    if not value:
        raise ValueError("E_UNIT_0652_INVALID")
    return Unit0652Result(key=key, value=value)

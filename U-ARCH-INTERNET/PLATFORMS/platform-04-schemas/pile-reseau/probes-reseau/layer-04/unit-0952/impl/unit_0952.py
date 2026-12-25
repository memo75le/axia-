from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0952Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0952Result:
    if not key:
        raise ValueError("E_UNIT_0952_INVALID")
    if not value:
        raise ValueError("E_UNIT_0952_INVALID")
    return Unit0952Result(key=key, value=value)

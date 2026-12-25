from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0673Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0673Result:
    if not key:
        raise ValueError("E_UNIT_0673_INVALID")
    if not value:
        raise ValueError("E_UNIT_0673_INVALID")
    return Unit0673Result(key=key, value=value)

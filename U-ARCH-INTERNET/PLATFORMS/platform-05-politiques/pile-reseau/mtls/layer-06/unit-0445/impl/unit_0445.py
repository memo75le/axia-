from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0445Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0445Result:
    if not key:
        raise ValueError("E_UNIT_0445_INVALID")
    if not value:
        raise ValueError("E_UNIT_0445_INVALID")
    return Unit0445Result(key=key, value=value)

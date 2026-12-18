from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0463Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0463Result:
    if not key:
        raise ValueError("E_UNIT_0463_INVALID")
    if not value:
        raise ValueError("E_UNIT_0463_INVALID")
    return Unit0463Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0214Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0214Result:
    if not key:
        raise ValueError("E_UNIT_0214_INVALID")
    if not value:
        raise ValueError("E_UNIT_0214_INVALID")
    return Unit0214Result(key=key, value=value)

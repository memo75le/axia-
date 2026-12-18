from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0078Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0078Result:
    if not key:
        raise ValueError("E_UNIT_0078_INVALID")
    if not value:
        raise ValueError("E_UNIT_0078_INVALID")
    return Unit0078Result(key=key, value=value)

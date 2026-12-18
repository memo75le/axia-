from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0563Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0563Result:
    if not key:
        raise ValueError("E_UNIT_0563_INVALID")
    if not value:
        raise ValueError("E_UNIT_0563_INVALID")
    return Unit0563Result(key=key, value=value)

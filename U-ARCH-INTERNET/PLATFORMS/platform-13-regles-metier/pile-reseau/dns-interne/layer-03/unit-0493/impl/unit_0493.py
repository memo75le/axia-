from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0493Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0493Result:
    if not key:
        raise ValueError("E_UNIT_0493_INVALID")
    if not value:
        raise ValueError("E_UNIT_0493_INVALID")
    return Unit0493Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0035Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0035Result:
    if not key:
        raise ValueError("E_UNIT_0035_INVALID")
    if not value:
        raise ValueError("E_UNIT_0035_INVALID")
    return Unit0035Result(key=key, value=value)

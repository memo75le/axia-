from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0538Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0538Result:
    if not key:
        raise ValueError("E_UNIT_0538_INVALID")
    if not value:
        raise ValueError("E_UNIT_0538_INVALID")
    return Unit0538Result(key=key, value=value)

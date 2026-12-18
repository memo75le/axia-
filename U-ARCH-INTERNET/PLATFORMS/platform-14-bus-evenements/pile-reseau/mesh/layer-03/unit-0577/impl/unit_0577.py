from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0577Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0577Result:
    if not key:
        raise ValueError("E_UNIT_0577_INVALID")
    if not value:
        raise ValueError("E_UNIT_0577_INVALID")
    return Unit0577Result(key=key, value=value)

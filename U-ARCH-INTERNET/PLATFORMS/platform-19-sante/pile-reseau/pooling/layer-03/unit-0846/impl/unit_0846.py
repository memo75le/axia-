from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0846Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0846Result:
    if not key:
        raise ValueError("E_UNIT_0846_INVALID")
    if not value:
        raise ValueError("E_UNIT_0846_INVALID")
    return Unit0846Result(key=key, value=value)

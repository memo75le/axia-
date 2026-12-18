from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0125Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0125Result:
    if not key:
        raise ValueError("E_UNIT_0125_INVALID")
    if not value:
        raise ValueError("E_UNIT_0125_INVALID")
    return Unit0125Result(key=key, value=value)

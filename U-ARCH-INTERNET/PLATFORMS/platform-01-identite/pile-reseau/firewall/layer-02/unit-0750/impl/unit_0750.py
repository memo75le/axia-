from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0750Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0750Result:
    if not key:
        raise ValueError("E_UNIT_0750_INVALID")
    if not value:
        raise ValueError("E_UNIT_0750_INVALID")
    return Unit0750Result(key=key, value=value)

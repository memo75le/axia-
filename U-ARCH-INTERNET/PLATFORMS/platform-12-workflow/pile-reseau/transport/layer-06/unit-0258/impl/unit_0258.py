from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0258Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0258Result:
    if not key:
        raise ValueError("E_UNIT_0258_INVALID")
    if not value:
        raise ValueError("E_UNIT_0258_INVALID")
    return Unit0258Result(key=key, value=value)

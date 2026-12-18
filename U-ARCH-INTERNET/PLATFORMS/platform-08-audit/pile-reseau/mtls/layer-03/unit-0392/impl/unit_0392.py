from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0392Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0392Result:
    if not key:
        raise ValueError("E_UNIT_0392_INVALID")
    if not value:
        raise ValueError("E_UNIT_0392_INVALID")
    return Unit0392Result(key=key, value=value)

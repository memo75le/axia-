from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0630Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0630Result:
    if not key:
        raise ValueError("E_UNIT_0630_INVALID")
    if not value:
        raise ValueError("E_UNIT_0630_INVALID")
    return Unit0630Result(key=key, value=value)

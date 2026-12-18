from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0502Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0502Result:
    if not key:
        raise ValueError("E_UNIT_0502_INVALID")
    if not value:
        raise ValueError("E_UNIT_0502_INVALID")
    return Unit0502Result(key=key, value=value)

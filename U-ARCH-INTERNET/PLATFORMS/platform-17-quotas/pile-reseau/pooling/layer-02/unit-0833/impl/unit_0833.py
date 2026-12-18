from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0833Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0833Result:
    if not key:
        raise ValueError("E_UNIT_0833_INVALID")
    if not value:
        raise ValueError("E_UNIT_0833_INVALID")
    return Unit0833Result(key=key, value=value)

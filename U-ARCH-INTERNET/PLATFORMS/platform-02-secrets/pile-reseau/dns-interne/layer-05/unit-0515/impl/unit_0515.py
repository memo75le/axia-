from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0515Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0515Result:
    if not key:
        raise ValueError("E_UNIT_0515_INVALID")
    if not value:
        raise ValueError("E_UNIT_0515_INVALID")
    return Unit0515Result(key=key, value=value)

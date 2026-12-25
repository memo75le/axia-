from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0767Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0767Result:
    if not key:
        raise ValueError("E_UNIT_0767_INVALID")
    if not value:
        raise ValueError("E_UNIT_0767_INVALID")
    return Unit0767Result(key=key, value=value)

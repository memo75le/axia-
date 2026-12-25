from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0311Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0311Result:
    if not key:
        raise ValueError("E_UNIT_0311_INVALID")
    if not value:
        raise ValueError("E_UNIT_0311_INVALID")
    return Unit0311Result(key=key, value=value)

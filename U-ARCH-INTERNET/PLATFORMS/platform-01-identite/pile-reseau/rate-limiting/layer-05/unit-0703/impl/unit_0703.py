from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0703Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0703Result:
    if not key:
        raise ValueError("E_UNIT_0703_INVALID")
    if not value:
        raise ValueError("E_UNIT_0703_INVALID")
    return Unit0703Result(key=key, value=value)

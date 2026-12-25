from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0008Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0008Result:
    if not key:
        raise ValueError("E_UNIT_0008_INVALID")
    if not value:
        raise ValueError("E_UNIT_0008_INVALID")
    return Unit0008Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0446Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0446Result:
    if not key:
        raise ValueError("E_UNIT_0446_INVALID")
    if not value:
        raise ValueError("E_UNIT_0446_INVALID")
    return Unit0446Result(key=key, value=value)

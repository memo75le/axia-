from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0406Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0406Result:
    if not key:
        raise ValueError("E_UNIT_0406_INVALID")
    if not value:
        raise ValueError("E_UNIT_0406_INVALID")
    return Unit0406Result(key=key, value=value)

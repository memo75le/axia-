from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0017Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0017Result:
    if not key:
        raise ValueError("E_UNIT_0017_INVALID")
    if not value:
        raise ValueError("E_UNIT_0017_INVALID")
    return Unit0017Result(key=key, value=value)

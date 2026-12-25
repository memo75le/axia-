from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0339Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0339Result:
    if not key:
        raise ValueError("E_UNIT_0339_INVALID")
    if not value:
        raise ValueError("E_UNIT_0339_INVALID")
    return Unit0339Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0679Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0679Result:
    if not key:
        raise ValueError("E_UNIT_0679_INVALID")
    if not value:
        raise ValueError("E_UNIT_0679_INVALID")
    return Unit0679Result(key=key, value=value)

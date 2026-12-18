from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0564Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0564Result:
    if not key:
        raise ValueError("E_UNIT_0564_INVALID")
    if not value:
        raise ValueError("E_UNIT_0564_INVALID")
    return Unit0564Result(key=key, value=value)

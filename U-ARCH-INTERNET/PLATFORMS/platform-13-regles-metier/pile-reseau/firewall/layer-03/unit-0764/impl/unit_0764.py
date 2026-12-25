from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0764Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0764Result:
    if not key:
        raise ValueError("E_UNIT_0764_INVALID")
    if not value:
        raise ValueError("E_UNIT_0764_INVALID")
    return Unit0764Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0183Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0183Result:
    if not key:
        raise ValueError("E_UNIT_0183_INVALID")
    if not value:
        raise ValueError("E_UNIT_0183_INVALID")
    return Unit0183Result(key=key, value=value)

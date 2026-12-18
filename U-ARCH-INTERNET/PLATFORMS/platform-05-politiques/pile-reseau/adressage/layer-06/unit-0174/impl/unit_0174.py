from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0174Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0174Result:
    if not key:
        raise ValueError("E_UNIT_0174_INVALID")
    if not value:
        raise ValueError("E_UNIT_0174_INVALID")
    return Unit0174Result(key=key, value=value)

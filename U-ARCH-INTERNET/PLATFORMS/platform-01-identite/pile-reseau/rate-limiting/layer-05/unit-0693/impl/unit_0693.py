from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0693Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0693Result:
    if not key:
        raise ValueError("E_UNIT_0693_INVALID")
    if not value:
        raise ValueError("E_UNIT_0693_INVALID")
    return Unit0693Result(key=key, value=value)

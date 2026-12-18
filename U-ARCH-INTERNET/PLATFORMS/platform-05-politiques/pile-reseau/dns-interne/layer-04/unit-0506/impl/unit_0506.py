from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0506Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0506Result:
    if not key:
        raise ValueError("E_UNIT_0506_INVALID")
    if not value:
        raise ValueError("E_UNIT_0506_INVALID")
    return Unit0506Result(key=key, value=value)

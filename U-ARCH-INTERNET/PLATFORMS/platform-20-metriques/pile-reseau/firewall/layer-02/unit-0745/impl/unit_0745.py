from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0745Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0745Result:
    if not key:
        raise ValueError("E_UNIT_0745_INVALID")
    if not value:
        raise ValueError("E_UNIT_0745_INVALID")
    return Unit0745Result(key=key, value=value)

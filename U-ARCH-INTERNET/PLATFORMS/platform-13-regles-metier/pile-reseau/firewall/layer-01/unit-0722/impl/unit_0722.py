from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0722Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0722Result:
    if not key:
        raise ValueError("E_UNIT_0722_INVALID")
    if not value:
        raise ValueError("E_UNIT_0722_INVALID")
    return Unit0722Result(key=key, value=value)

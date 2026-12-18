from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0432Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0432Result:
    if not key:
        raise ValueError("E_UNIT_0432_INVALID")
    if not value:
        raise ValueError("E_UNIT_0432_INVALID")
    return Unit0432Result(key=key, value=value)

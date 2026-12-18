from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0521Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0521Result:
    if not key:
        raise ValueError("E_UNIT_0521_INVALID")
    if not value:
        raise ValueError("E_UNIT_0521_INVALID")
    return Unit0521Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0531Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0531Result:
    if not key:
        raise ValueError("E_UNIT_0531_INVALID")
    if not value:
        raise ValueError("E_UNIT_0531_INVALID")
    return Unit0531Result(key=key, value=value)

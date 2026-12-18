from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0109Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0109Result:
    if not key:
        raise ValueError("E_UNIT_0109_INVALID")
    if not value:
        raise ValueError("E_UNIT_0109_INVALID")
    return Unit0109Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0103Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0103Result:
    if not key:
        raise ValueError("E_UNIT_0103_INVALID")
    if not value:
        raise ValueError("E_UNIT_0103_INVALID")
    return Unit0103Result(key=key, value=value)

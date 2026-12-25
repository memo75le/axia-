from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0704Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0704Result:
    if not key:
        raise ValueError("E_UNIT_0704_INVALID")
    if not value:
        raise ValueError("E_UNIT_0704_INVALID")
    return Unit0704Result(key=key, value=value)

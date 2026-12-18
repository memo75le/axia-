from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0158Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0158Result:
    if not key:
        raise ValueError("E_UNIT_0158_INVALID")
    if not value:
        raise ValueError("E_UNIT_0158_INVALID")
    return Unit0158Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0138Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0138Result:
    if not key:
        raise ValueError("E_UNIT_0138_INVALID")
    if not value:
        raise ValueError("E_UNIT_0138_INVALID")
    return Unit0138Result(key=key, value=value)

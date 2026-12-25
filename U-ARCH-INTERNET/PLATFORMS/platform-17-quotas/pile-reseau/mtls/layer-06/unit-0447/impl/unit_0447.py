from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0447Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0447Result:
    if not key:
        raise ValueError("E_UNIT_0447_INVALID")
    if not value:
        raise ValueError("E_UNIT_0447_INVALID")
    return Unit0447Result(key=key, value=value)

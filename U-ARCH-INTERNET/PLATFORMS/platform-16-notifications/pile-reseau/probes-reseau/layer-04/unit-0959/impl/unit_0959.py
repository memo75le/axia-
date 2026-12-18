from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0959Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0959Result:
    if not key:
        raise ValueError("E_UNIT_0959_INVALID")
    if not value:
        raise ValueError("E_UNIT_0959_INVALID")
    return Unit0959Result(key=key, value=value)

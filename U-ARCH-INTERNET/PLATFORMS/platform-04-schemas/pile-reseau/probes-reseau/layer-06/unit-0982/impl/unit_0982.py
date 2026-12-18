from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0982Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0982Result:
    if not key:
        raise ValueError("E_UNIT_0982_INVALID")
    if not value:
        raise ValueError("E_UNIT_0982_INVALID")
    return Unit0982Result(key=key, value=value)

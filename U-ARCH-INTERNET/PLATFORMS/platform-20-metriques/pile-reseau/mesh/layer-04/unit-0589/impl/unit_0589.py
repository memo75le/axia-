from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0589Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0589Result:
    if not key:
        raise ValueError("E_UNIT_0589_INVALID")
    if not value:
        raise ValueError("E_UNIT_0589_INVALID")
    return Unit0589Result(key=key, value=value)

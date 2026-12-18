from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0598Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0598Result:
    if not key:
        raise ValueError("E_UNIT_0598_INVALID")
    if not value:
        raise ValueError("E_UNIT_0598_INVALID")
    return Unit0598Result(key=key, value=value)

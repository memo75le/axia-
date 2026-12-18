from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0321Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0321Result:
    if not key:
        raise ValueError("E_UNIT_0321_INVALID")
    if not value:
        raise ValueError("E_UNIT_0321_INVALID")
    return Unit0321Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0399Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0399Result:
    if not key:
        raise ValueError("E_UNIT_0399_INVALID")
    if not value:
        raise ValueError("E_UNIT_0399_INVALID")
    return Unit0399Result(key=key, value=value)

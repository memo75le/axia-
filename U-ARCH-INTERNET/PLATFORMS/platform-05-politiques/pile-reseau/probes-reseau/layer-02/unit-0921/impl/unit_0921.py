from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0921Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0921Result:
    if not key:
        raise ValueError("E_UNIT_0921_INVALID")
    if not value:
        raise ValueError("E_UNIT_0921_INVALID")
    return Unit0921Result(key=key, value=value)

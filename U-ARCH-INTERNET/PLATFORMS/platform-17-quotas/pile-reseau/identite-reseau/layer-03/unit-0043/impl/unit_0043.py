from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0043Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0043Result:
    if not key:
        raise ValueError("E_UNIT_0043_INVALID")
    if not value:
        raise ValueError("E_UNIT_0043_INVALID")
    return Unit0043Result(key=key, value=value)

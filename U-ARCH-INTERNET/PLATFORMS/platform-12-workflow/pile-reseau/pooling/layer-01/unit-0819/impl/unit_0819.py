from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0819Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0819Result:
    if not key:
        raise ValueError("E_UNIT_0819_INVALID")
    if not value:
        raise ValueError("E_UNIT_0819_INVALID")
    return Unit0819Result(key=key, value=value)

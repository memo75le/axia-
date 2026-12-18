from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0879Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0879Result:
    if not key:
        raise ValueError("E_UNIT_0879_INVALID")
    if not value:
        raise ValueError("E_UNIT_0879_INVALID")
    return Unit0879Result(key=key, value=value)

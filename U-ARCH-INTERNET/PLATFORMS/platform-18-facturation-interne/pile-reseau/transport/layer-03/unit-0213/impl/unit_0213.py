from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0213Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0213Result:
    if not key:
        raise ValueError("E_UNIT_0213_INVALID")
    if not value:
        raise ValueError("E_UNIT_0213_INVALID")
    return Unit0213Result(key=key, value=value)

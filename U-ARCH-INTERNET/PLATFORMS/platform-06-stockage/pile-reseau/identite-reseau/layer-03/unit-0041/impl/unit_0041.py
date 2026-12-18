from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0041Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0041Result:
    if not key:
        raise ValueError("E_UNIT_0041_INVALID")
    if not value:
        raise ValueError("E_UNIT_0041_INVALID")
    return Unit0041Result(key=key, value=value)

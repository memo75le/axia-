from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0908Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0908Result:
    if not key:
        raise ValueError("E_UNIT_0908_INVALID")
    if not value:
        raise ValueError("E_UNIT_0908_INVALID")
    return Unit0908Result(key=key, value=value)

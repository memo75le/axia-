from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0168Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0168Result:
    if not key:
        raise ValueError("E_UNIT_0168_INVALID")
    if not value:
        raise ValueError("E_UNIT_0168_INVALID")
    return Unit0168Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0516Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0516Result:
    if not key:
        raise ValueError("E_UNIT_0516_INVALID")
    if not value:
        raise ValueError("E_UNIT_0516_INVALID")
    return Unit0516Result(key=key, value=value)

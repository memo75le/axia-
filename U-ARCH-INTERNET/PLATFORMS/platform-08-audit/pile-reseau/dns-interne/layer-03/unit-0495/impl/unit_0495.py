from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0495Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0495Result:
    if not key:
        raise ValueError("E_UNIT_0495_INVALID")
    if not value:
        raise ValueError("E_UNIT_0495_INVALID")
    return Unit0495Result(key=key, value=value)

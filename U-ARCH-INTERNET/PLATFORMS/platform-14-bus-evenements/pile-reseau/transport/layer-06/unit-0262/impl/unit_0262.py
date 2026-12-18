from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0262Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0262Result:
    if not key:
        raise ValueError("E_UNIT_0262_INVALID")
    if not value:
        raise ValueError("E_UNIT_0262_INVALID")
    return Unit0262Result(key=key, value=value)

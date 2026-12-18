from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0726Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0726Result:
    if not key:
        raise ValueError("E_UNIT_0726_INVALID")
    if not value:
        raise ValueError("E_UNIT_0726_INVALID")
    return Unit0726Result(key=key, value=value)

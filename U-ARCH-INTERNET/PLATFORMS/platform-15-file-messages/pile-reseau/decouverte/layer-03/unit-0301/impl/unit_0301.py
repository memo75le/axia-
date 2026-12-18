from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0301Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0301Result:
    if not key:
        raise ValueError("E_UNIT_0301_INVALID")
    if not value:
        raise ValueError("E_UNIT_0301_INVALID")
    return Unit0301Result(key=key, value=value)

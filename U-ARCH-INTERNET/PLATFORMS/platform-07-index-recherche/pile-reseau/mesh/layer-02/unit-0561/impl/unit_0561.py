from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0561Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0561Result:
    if not key:
        raise ValueError("E_UNIT_0561_INVALID")
    if not value:
        raise ValueError("E_UNIT_0561_INVALID")
    return Unit0561Result(key=key, value=value)

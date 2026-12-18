from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0690Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0690Result:
    if not key:
        raise ValueError("E_UNIT_0690_INVALID")
    if not value:
        raise ValueError("E_UNIT_0690_INVALID")
    return Unit0690Result(key=key, value=value)

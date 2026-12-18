from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0157Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0157Result:
    if not key:
        raise ValueError("E_UNIT_0157_INVALID")
    if not value:
        raise ValueError("E_UNIT_0157_INVALID")
    return Unit0157Result(key=key, value=value)

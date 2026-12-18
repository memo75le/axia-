from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0126Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0126Result:
    if not key:
        raise ValueError("E_UNIT_0126_INVALID")
    if not value:
        raise ValueError("E_UNIT_0126_INVALID")
    return Unit0126Result(key=key, value=value)

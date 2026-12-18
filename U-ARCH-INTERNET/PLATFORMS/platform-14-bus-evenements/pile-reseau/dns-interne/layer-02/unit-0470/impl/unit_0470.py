from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0470Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0470Result:
    if not key:
        raise ValueError("E_UNIT_0470_INVALID")
    if not value:
        raise ValueError("E_UNIT_0470_INVALID")
    return Unit0470Result(key=key, value=value)

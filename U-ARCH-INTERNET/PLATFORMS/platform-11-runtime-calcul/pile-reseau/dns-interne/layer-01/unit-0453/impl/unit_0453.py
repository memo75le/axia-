from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0453Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0453Result:
    if not key:
        raise ValueError("E_UNIT_0453_INVALID")
    if not value:
        raise ValueError("E_UNIT_0453_INVALID")
    return Unit0453Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0708Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0708Result:
    if not key:
        raise ValueError("E_UNIT_0708_INVALID")
    if not value:
        raise ValueError("E_UNIT_0708_INVALID")
    return Unit0708Result(key=key, value=value)

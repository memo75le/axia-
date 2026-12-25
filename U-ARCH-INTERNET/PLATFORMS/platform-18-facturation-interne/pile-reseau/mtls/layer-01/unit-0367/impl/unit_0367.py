from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0367Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0367Result:
    if not key:
        raise ValueError("E_UNIT_0367_INVALID")
    if not value:
        raise ValueError("E_UNIT_0367_INVALID")
    return Unit0367Result(key=key, value=value)

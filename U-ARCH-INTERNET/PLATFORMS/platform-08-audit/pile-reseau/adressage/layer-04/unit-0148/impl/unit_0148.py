from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0148Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0148Result:
    if not key:
        raise ValueError("E_UNIT_0148_INVALID")
    if not value:
        raise ValueError("E_UNIT_0148_INVALID")
    return Unit0148Result(key=key, value=value)

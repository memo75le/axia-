from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0055Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0055Result:
    if not key:
        raise ValueError("E_UNIT_0055_INVALID")
    if not value:
        raise ValueError("E_UNIT_0055_INVALID")
    return Unit0055Result(key=key, value=value)

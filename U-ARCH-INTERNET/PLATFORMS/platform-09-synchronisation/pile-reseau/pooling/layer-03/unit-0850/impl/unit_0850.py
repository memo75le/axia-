from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0850Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0850Result:
    if not key:
        raise ValueError("E_UNIT_0850_INVALID")
    if not value:
        raise ValueError("E_UNIT_0850_INVALID")
    return Unit0850Result(key=key, value=value)

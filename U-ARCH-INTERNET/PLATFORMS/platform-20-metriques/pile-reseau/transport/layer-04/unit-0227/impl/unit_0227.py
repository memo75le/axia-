from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0227Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0227Result:
    if not key:
        raise ValueError("E_UNIT_0227_INVALID")
    if not value:
        raise ValueError("E_UNIT_0227_INVALID")
    return Unit0227Result(key=key, value=value)

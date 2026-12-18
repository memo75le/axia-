from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0119Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0119Result:
    if not key:
        raise ValueError("E_UNIT_0119_INVALID")
    if not value:
        raise ValueError("E_UNIT_0119_INVALID")
    return Unit0119Result(key=key, value=value)

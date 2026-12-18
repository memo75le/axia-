from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0730Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0730Result:
    if not key:
        raise ValueError("E_UNIT_0730_INVALID")
    if not value:
        raise ValueError("E_UNIT_0730_INVALID")
    return Unit0730Result(key=key, value=value)

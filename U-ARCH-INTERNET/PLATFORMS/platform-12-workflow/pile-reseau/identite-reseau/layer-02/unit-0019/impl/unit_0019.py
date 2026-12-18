from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0019Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0019Result:
    if not key:
        raise ValueError("E_UNIT_0019_INVALID")
    if not value:
        raise ValueError("E_UNIT_0019_INVALID")
    return Unit0019Result(key=key, value=value)

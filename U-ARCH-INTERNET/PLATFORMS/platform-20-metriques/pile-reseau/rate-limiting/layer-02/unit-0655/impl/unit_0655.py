from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0655Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0655Result:
    if not key:
        raise ValueError("E_UNIT_0655_INVALID")
    if not value:
        raise ValueError("E_UNIT_0655_INVALID")
    return Unit0655Result(key=key, value=value)

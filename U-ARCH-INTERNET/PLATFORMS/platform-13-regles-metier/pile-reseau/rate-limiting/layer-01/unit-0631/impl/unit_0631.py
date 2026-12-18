from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0631Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0631Result:
    if not key:
        raise ValueError("E_UNIT_0631_INVALID")
    if not value:
        raise ValueError("E_UNIT_0631_INVALID")
    return Unit0631Result(key=key, value=value)

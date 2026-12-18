from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0719Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0719Result:
    if not key:
        raise ValueError("E_UNIT_0719_INVALID")
    if not value:
        raise ValueError("E_UNIT_0719_INVALID")
    return Unit0719Result(key=key, value=value)

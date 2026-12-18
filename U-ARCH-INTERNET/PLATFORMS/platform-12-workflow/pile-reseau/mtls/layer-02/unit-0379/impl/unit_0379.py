from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0379Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0379Result:
    if not key:
        raise ValueError("E_UNIT_0379_INVALID")
    if not value:
        raise ValueError("E_UNIT_0379_INVALID")
    return Unit0379Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0257Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0257Result:
    if not key:
        raise ValueError("E_UNIT_0257_INVALID")
    if not value:
        raise ValueError("E_UNIT_0257_INVALID")
    return Unit0257Result(key=key, value=value)

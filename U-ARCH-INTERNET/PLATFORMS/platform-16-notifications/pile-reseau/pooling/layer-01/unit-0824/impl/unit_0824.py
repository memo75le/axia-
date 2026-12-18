from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0824Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0824Result:
    if not key:
        raise ValueError("E_UNIT_0824_INVALID")
    if not value:
        raise ValueError("E_UNIT_0824_INVALID")
    return Unit0824Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0332Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0332Result:
    if not key:
        raise ValueError("E_UNIT_0332_INVALID")
    if not value:
        raise ValueError("E_UNIT_0332_INVALID")
    return Unit0332Result(key=key, value=value)

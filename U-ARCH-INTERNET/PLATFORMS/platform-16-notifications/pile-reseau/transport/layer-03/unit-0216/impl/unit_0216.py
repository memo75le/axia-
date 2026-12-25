from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0216Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0216Result:
    if not key:
        raise ValueError("E_UNIT_0216_INVALID")
    if not value:
        raise ValueError("E_UNIT_0216_INVALID")
    return Unit0216Result(key=key, value=value)

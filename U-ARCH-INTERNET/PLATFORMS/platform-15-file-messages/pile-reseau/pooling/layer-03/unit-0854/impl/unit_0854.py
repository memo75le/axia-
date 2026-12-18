from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0854Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0854Result:
    if not key:
        raise ValueError("E_UNIT_0854_INVALID")
    if not value:
        raise ValueError("E_UNIT_0854_INVALID")
    return Unit0854Result(key=key, value=value)

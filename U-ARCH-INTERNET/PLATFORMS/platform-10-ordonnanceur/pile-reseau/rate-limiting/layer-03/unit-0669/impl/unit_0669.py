from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0669Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0669Result:
    if not key:
        raise ValueError("E_UNIT_0669_INVALID")
    if not value:
        raise ValueError("E_UNIT_0669_INVALID")
    return Unit0669Result(key=key, value=value)

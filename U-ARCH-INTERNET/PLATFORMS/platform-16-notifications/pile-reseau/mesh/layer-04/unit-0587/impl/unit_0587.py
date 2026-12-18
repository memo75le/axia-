from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0587Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0587Result:
    if not key:
        raise ValueError("E_UNIT_0587_INVALID")
    if not value:
        raise ValueError("E_UNIT_0587_INVALID")
    return Unit0587Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0699Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0699Result:
    if not key:
        raise ValueError("E_UNIT_0699_INVALID")
    if not value:
        raise ValueError("E_UNIT_0699_INVALID")
    return Unit0699Result(key=key, value=value)

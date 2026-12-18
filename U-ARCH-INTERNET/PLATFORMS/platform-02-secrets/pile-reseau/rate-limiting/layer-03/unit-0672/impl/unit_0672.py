from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0672Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0672Result:
    if not key:
        raise ValueError("E_UNIT_0672_INVALID")
    if not value:
        raise ValueError("E_UNIT_0672_INVALID")
    return Unit0672Result(key=key, value=value)

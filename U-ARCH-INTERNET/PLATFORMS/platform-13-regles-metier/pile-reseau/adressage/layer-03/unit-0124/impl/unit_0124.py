from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0124Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0124Result:
    if not key:
        raise ValueError("E_UNIT_0124_INVALID")
    if not value:
        raise ValueError("E_UNIT_0124_INVALID")
    return Unit0124Result(key=key, value=value)

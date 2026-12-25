from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0796Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0796Result:
    if not key:
        raise ValueError("E_UNIT_0796_INVALID")
    if not value:
        raise ValueError("E_UNIT_0796_INVALID")
    return Unit0796Result(key=key, value=value)

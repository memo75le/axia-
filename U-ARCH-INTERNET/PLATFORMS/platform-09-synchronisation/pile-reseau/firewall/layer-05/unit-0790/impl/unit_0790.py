from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0790Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0790Result:
    if not key:
        raise ValueError("E_UNIT_0790_INVALID")
    if not value:
        raise ValueError("E_UNIT_0790_INVALID")
    return Unit0790Result(key=key, value=value)

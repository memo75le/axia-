from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0985Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0985Result:
    if not key:
        raise ValueError("E_UNIT_0985_INVALID")
    if not value:
        raise ValueError("E_UNIT_0985_INVALID")
    return Unit0985Result(key=key, value=value)

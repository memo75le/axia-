from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0583Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0583Result:
    if not key:
        raise ValueError("E_UNIT_0583_INVALID")
    if not value:
        raise ValueError("E_UNIT_0583_INVALID")
    return Unit0583Result(key=key, value=value)

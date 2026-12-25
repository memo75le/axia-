from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0037Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0037Result:
    if not key:
        raise ValueError("E_UNIT_0037_INVALID")
    if not value:
        raise ValueError("E_UNIT_0037_INVALID")
    return Unit0037Result(key=key, value=value)

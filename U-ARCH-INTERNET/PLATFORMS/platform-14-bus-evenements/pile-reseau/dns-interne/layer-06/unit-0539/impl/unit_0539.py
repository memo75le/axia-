from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0539Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0539Result:
    if not key:
        raise ValueError("E_UNIT_0539_INVALID")
    if not value:
        raise ValueError("E_UNIT_0539_INVALID")
    return Unit0539Result(key=key, value=value)

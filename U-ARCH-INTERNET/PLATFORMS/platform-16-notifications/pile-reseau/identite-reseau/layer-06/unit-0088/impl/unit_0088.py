from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0088Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0088Result:
    if not key:
        raise ValueError("E_UNIT_0088_INVALID")
    if not value:
        raise ValueError("E_UNIT_0088_INVALID")
    return Unit0088Result(key=key, value=value)

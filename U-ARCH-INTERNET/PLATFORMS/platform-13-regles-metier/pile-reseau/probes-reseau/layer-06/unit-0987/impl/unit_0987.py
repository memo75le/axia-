from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0987Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0987Result:
    if not key:
        raise ValueError("E_UNIT_0987_INVALID")
    if not value:
        raise ValueError("E_UNIT_0987_INVALID")
    return Unit0987Result(key=key, value=value)

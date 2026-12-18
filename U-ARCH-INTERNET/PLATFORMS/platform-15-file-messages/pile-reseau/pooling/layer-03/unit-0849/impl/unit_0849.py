from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0849Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0849Result:
    if not key:
        raise ValueError("E_UNIT_0849_INVALID")
    if not value:
        raise ValueError("E_UNIT_0849_INVALID")
    return Unit0849Result(key=key, value=value)

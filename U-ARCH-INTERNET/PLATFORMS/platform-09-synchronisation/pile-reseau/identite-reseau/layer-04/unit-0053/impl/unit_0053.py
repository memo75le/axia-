from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0053Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0053Result:
    if not key:
        raise ValueError("E_UNIT_0053_INVALID")
    if not value:
        raise ValueError("E_UNIT_0053_INVALID")
    return Unit0053Result(key=key, value=value)

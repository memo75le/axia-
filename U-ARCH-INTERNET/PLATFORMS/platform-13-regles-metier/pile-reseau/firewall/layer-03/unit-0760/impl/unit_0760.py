from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0760Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0760Result:
    if not key:
        raise ValueError("E_UNIT_0760_INVALID")
    if not value:
        raise ValueError("E_UNIT_0760_INVALID")
    return Unit0760Result(key=key, value=value)

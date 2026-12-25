from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0676Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0676Result:
    if not key:
        raise ValueError("E_UNIT_0676_INVALID")
    if not value:
        raise ValueError("E_UNIT_0676_INVALID")
    return Unit0676Result(key=key, value=value)

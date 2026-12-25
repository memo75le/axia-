from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0012Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0012Result:
    if not key:
        raise ValueError("E_UNIT_0012_INVALID")
    if not value:
        raise ValueError("E_UNIT_0012_INVALID")
    return Unit0012Result(key=key, value=value)

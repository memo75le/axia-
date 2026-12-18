from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0847Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0847Result:
    if not key:
        raise ValueError("E_UNIT_0847_INVALID")
    if not value:
        raise ValueError("E_UNIT_0847_INVALID")
    return Unit0847Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0678Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0678Result:
    if not key:
        raise ValueError("E_UNIT_0678_INVALID")
    if not value:
        raise ValueError("E_UNIT_0678_INVALID")
    return Unit0678Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0714Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0714Result:
    if not key:
        raise ValueError("E_UNIT_0714_INVALID")
    if not value:
        raise ValueError("E_UNIT_0714_INVALID")
    return Unit0714Result(key=key, value=value)

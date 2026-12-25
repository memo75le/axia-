from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0944Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0944Result:
    if not key:
        raise ValueError("E_UNIT_0944_INVALID")
    if not value:
        raise ValueError("E_UNIT_0944_INVALID")
    return Unit0944Result(key=key, value=value)

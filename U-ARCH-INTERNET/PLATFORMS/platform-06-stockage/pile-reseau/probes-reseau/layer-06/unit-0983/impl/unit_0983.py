from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0983Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0983Result:
    if not key:
        raise ValueError("E_UNIT_0983_INVALID")
    if not value:
        raise ValueError("E_UNIT_0983_INVALID")
    return Unit0983Result(key=key, value=value)

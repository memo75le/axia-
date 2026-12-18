from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0460Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0460Result:
    if not key:
        raise ValueError("E_UNIT_0460_INVALID")
    if not value:
        raise ValueError("E_UNIT_0460_INVALID")
    return Unit0460Result(key=key, value=value)

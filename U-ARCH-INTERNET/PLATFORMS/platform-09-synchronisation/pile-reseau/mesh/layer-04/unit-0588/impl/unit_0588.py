from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0588Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0588Result:
    if not key:
        raise ValueError("E_UNIT_0588_INVALID")
    if not value:
        raise ValueError("E_UNIT_0588_INVALID")
    return Unit0588Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0905Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0905Result:
    if not key:
        raise ValueError("E_UNIT_0905_INVALID")
    if not value:
        raise ValueError("E_UNIT_0905_INVALID")
    return Unit0905Result(key=key, value=value)

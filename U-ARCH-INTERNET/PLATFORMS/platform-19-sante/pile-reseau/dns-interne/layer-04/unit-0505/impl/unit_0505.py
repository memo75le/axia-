from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0505Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0505Result:
    if not key:
        raise ValueError("E_UNIT_0505_INVALID")
    if not value:
        raise ValueError("E_UNIT_0505_INVALID")
    return Unit0505Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0344Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0344Result:
    if not key:
        raise ValueError("E_UNIT_0344_INVALID")
    if not value:
        raise ValueError("E_UNIT_0344_INVALID")
    return Unit0344Result(key=key, value=value)

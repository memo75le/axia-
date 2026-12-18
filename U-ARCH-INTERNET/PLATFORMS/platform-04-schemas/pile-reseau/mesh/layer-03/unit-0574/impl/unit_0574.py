from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0574Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0574Result:
    if not key:
        raise ValueError("E_UNIT_0574_INVALID")
    if not value:
        raise ValueError("E_UNIT_0574_INVALID")
    return Unit0574Result(key=key, value=value)

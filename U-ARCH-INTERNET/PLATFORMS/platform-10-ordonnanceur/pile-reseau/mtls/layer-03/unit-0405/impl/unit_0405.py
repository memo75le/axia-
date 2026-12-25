from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0405Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0405Result:
    if not key:
        raise ValueError("E_UNIT_0405_INVALID")
    if not value:
        raise ValueError("E_UNIT_0405_INVALID")
    return Unit0405Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0980Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0980Result:
    if not key:
        raise ValueError("E_UNIT_0980_INVALID")
    if not value:
        raise ValueError("E_UNIT_0980_INVALID")
    return Unit0980Result(key=key, value=value)

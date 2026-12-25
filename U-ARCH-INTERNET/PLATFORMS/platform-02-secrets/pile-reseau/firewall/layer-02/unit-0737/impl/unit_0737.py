from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0737Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0737Result:
    if not key:
        raise ValueError("E_UNIT_0737_INVALID")
    if not value:
        raise ValueError("E_UNIT_0737_INVALID")
    return Unit0737Result(key=key, value=value)

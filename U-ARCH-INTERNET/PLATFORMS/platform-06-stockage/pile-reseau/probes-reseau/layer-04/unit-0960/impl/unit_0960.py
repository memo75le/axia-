from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0960Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0960Result:
    if not key:
        raise ValueError("E_UNIT_0960_INVALID")
    if not value:
        raise ValueError("E_UNIT_0960_INVALID")
    return Unit0960Result(key=key, value=value)

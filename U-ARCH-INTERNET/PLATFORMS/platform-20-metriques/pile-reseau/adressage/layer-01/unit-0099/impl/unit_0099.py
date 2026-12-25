from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0099Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0099Result:
    if not key:
        raise ValueError("E_UNIT_0099_INVALID")
    if not value:
        raise ValueError("E_UNIT_0099_INVALID")
    return Unit0099Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0106Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0106Result:
    if not key:
        raise ValueError("E_UNIT_0106_INVALID")
    if not value:
        raise ValueError("E_UNIT_0106_INVALID")
    return Unit0106Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0104Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0104Result:
    if not key:
        raise ValueError("E_UNIT_0104_INVALID")
    if not value:
        raise ValueError("E_UNIT_0104_INVALID")
    return Unit0104Result(key=key, value=value)

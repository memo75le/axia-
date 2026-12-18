from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0417Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0417Result:
    if not key:
        raise ValueError("E_UNIT_0417_INVALID")
    if not value:
        raise ValueError("E_UNIT_0417_INVALID")
    return Unit0417Result(key=key, value=value)

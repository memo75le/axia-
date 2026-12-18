from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0568Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0568Result:
    if not key:
        raise ValueError("E_UNIT_0568_INVALID")
    if not value:
        raise ValueError("E_UNIT_0568_INVALID")
    return Unit0568Result(key=key, value=value)

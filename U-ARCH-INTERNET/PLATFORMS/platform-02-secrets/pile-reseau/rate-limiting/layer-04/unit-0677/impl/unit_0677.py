from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0677Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0677Result:
    if not key:
        raise ValueError("E_UNIT_0677_INVALID")
    if not value:
        raise ValueError("E_UNIT_0677_INVALID")
    return Unit0677Result(key=key, value=value)

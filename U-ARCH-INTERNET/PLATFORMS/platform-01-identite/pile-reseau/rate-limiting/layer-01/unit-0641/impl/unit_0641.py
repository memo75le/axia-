from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0641Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0641Result:
    if not key:
        raise ValueError("E_UNIT_0641_INVALID")
    if not value:
        raise ValueError("E_UNIT_0641_INVALID")
    return Unit0641Result(key=key, value=value)

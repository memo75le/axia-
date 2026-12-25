from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0117Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0117Result:
    if not key:
        raise ValueError("E_UNIT_0117_INVALID")
    if not value:
        raise ValueError("E_UNIT_0117_INVALID")
    return Unit0117Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0511Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0511Result:
    if not key:
        raise ValueError("E_UNIT_0511_INVALID")
    if not value:
        raise ValueError("E_UNIT_0511_INVALID")
    return Unit0511Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0091Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0091Result:
    if not key:
        raise ValueError("E_UNIT_0091_INVALID")
    if not value:
        raise ValueError("E_UNIT_0091_INVALID")
    return Unit0091Result(key=key, value=value)

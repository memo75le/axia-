from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0328Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0328Result:
    if not key:
        raise ValueError("E_UNIT_0328_INVALID")
    if not value:
        raise ValueError("E_UNIT_0328_INVALID")
    return Unit0328Result(key=key, value=value)

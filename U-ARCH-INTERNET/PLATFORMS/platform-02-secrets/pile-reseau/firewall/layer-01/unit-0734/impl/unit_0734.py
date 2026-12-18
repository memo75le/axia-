from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0734Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0734Result:
    if not key:
        raise ValueError("E_UNIT_0734_INVALID")
    if not value:
        raise ValueError("E_UNIT_0734_INVALID")
    return Unit0734Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0433Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0433Result:
    if not key:
        raise ValueError("E_UNIT_0433_INVALID")
    if not value:
        raise ValueError("E_UNIT_0433_INVALID")
    return Unit0433Result(key=key, value=value)

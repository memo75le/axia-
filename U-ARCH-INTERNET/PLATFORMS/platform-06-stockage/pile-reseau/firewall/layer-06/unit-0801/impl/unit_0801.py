from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0801Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0801Result:
    if not key:
        raise ValueError("E_UNIT_0801_INVALID")
    if not value:
        raise ValueError("E_UNIT_0801_INVALID")
    return Unit0801Result(key=key, value=value)

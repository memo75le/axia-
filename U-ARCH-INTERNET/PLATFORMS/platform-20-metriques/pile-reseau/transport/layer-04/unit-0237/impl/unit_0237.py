from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0237Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0237Result:
    if not key:
        raise ValueError("E_UNIT_0237_INVALID")
    if not value:
        raise ValueError("E_UNIT_0237_INVALID")
    return Unit0237Result(key=key, value=value)

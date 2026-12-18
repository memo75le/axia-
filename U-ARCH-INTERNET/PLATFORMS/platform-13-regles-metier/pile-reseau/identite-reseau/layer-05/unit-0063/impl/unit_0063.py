from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0063Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0063Result:
    if not key:
        raise ValueError("E_UNIT_0063_INVALID")
    if not value:
        raise ValueError("E_UNIT_0063_INVALID")
    return Unit0063Result(key=key, value=value)

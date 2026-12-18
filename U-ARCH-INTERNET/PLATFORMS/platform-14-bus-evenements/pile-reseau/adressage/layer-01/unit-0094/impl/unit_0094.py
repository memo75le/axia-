from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0094Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0094Result:
    if not key:
        raise ValueError("E_UNIT_0094_INVALID")
    if not value:
        raise ValueError("E_UNIT_0094_INVALID")
    return Unit0094Result(key=key, value=value)

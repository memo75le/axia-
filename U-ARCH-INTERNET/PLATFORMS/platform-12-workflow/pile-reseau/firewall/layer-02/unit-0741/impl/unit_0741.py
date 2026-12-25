from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0741Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0741Result:
    if not key:
        raise ValueError("E_UNIT_0741_INVALID")
    if not value:
        raise ValueError("E_UNIT_0741_INVALID")
    return Unit0741Result(key=key, value=value)

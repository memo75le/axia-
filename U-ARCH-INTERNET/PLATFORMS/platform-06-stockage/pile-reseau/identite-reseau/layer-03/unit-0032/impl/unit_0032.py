from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0032Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0032Result:
    if not key:
        raise ValueError("E_UNIT_0032_INVALID")
    if not value:
        raise ValueError("E_UNIT_0032_INVALID")
    return Unit0032Result(key=key, value=value)

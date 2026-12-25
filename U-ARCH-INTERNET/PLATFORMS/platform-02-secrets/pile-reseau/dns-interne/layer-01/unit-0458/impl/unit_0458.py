from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0458Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0458Result:
    if not key:
        raise ValueError("E_UNIT_0458_INVALID")
    if not value:
        raise ValueError("E_UNIT_0458_INVALID")
    return Unit0458Result(key=key, value=value)

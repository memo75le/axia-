from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0899Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0899Result:
    if not key:
        raise ValueError("E_UNIT_0899_INVALID")
    if not value:
        raise ValueError("E_UNIT_0899_INVALID")
    return Unit0899Result(key=key, value=value)

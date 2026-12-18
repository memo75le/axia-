from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0423Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0423Result:
    if not key:
        raise ValueError("E_UNIT_0423_INVALID")
    if not value:
        raise ValueError("E_UNIT_0423_INVALID")
    return Unit0423Result(key=key, value=value)

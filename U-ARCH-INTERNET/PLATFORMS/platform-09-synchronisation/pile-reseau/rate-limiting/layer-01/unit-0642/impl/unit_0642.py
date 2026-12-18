from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0642Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0642Result:
    if not key:
        raise ValueError("E_UNIT_0642_INVALID")
    if not value:
        raise ValueError("E_UNIT_0642_INVALID")
    return Unit0642Result(key=key, value=value)

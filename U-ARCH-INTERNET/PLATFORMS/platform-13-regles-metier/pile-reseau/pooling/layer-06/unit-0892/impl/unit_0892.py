from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0892Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0892Result:
    if not key:
        raise ValueError("E_UNIT_0892_INVALID")
    if not value:
        raise ValueError("E_UNIT_0892_INVALID")
    return Unit0892Result(key=key, value=value)

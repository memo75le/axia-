from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0198Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0198Result:
    if not key:
        raise ValueError("E_UNIT_0198_INVALID")
    if not value:
        raise ValueError("E_UNIT_0198_INVALID")
    return Unit0198Result(key=key, value=value)

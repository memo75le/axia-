from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0986Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0986Result:
    if not key:
        raise ValueError("E_UNIT_0986_INVALID")
    if not value:
        raise ValueError("E_UNIT_0986_INVALID")
    return Unit0986Result(key=key, value=value)

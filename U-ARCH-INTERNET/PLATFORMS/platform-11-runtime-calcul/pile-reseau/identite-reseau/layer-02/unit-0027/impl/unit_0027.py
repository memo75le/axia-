from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0027Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0027Result:
    if not key:
        raise ValueError("E_UNIT_0027_INVALID")
    if not value:
        raise ValueError("E_UNIT_0027_INVALID")
    return Unit0027Result(key=key, value=value)

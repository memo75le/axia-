from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0427Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0427Result:
    if not key:
        raise ValueError("E_UNIT_0427_INVALID")
    if not value:
        raise ValueError("E_UNIT_0427_INVALID")
    return Unit0427Result(key=key, value=value)

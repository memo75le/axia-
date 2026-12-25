from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0461Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0461Result:
    if not key:
        raise ValueError("E_UNIT_0461_INVALID")
    if not value:
        raise ValueError("E_UNIT_0461_INVALID")
    return Unit0461Result(key=key, value=value)

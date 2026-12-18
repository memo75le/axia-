from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0366Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0366Result:
    if not key:
        raise ValueError("E_UNIT_0366_INVALID")
    if not value:
        raise ValueError("E_UNIT_0366_INVALID")
    return Unit0366Result(key=key, value=value)

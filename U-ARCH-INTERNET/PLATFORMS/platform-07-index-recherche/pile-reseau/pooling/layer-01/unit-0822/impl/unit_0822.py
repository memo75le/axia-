from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0822Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0822Result:
    if not key:
        raise ValueError("E_UNIT_0822_INVALID")
    if not value:
        raise ValueError("E_UNIT_0822_INVALID")
    return Unit0822Result(key=key, value=value)

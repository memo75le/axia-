from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0123Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0123Result:
    if not key:
        raise ValueError("E_UNIT_0123_INVALID")
    if not value:
        raise ValueError("E_UNIT_0123_INVALID")
    return Unit0123Result(key=key, value=value)

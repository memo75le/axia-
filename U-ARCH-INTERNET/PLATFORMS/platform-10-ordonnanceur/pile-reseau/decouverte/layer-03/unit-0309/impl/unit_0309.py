from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0309Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0309Result:
    if not key:
        raise ValueError("E_UNIT_0309_INVALID")
    if not value:
        raise ValueError("E_UNIT_0309_INVALID")
    return Unit0309Result(key=key, value=value)

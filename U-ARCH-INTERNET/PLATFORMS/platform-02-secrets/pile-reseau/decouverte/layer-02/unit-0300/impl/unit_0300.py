from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0300Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0300Result:
    if not key:
        raise ValueError("E_UNIT_0300_INVALID")
    if not value:
        raise ValueError("E_UNIT_0300_INVALID")
    return Unit0300Result(key=key, value=value)

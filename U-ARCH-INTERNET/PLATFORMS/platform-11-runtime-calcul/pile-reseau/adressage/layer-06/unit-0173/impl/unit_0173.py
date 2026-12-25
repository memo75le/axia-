from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0173Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0173Result:
    if not key:
        raise ValueError("E_UNIT_0173_INVALID")
    if not value:
        raise ValueError("E_UNIT_0173_INVALID")
    return Unit0173Result(key=key, value=value)

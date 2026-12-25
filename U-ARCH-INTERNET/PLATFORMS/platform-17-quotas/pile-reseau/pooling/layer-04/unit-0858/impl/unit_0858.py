from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0858Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0858Result:
    if not key:
        raise ValueError("E_UNIT_0858_INVALID")
    if not value:
        raise ValueError("E_UNIT_0858_INVALID")
    return Unit0858Result(key=key, value=value)

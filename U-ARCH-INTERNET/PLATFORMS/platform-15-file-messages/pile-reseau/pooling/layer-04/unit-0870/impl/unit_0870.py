from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0870Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0870Result:
    if not key:
        raise ValueError("E_UNIT_0870_INVALID")
    if not value:
        raise ValueError("E_UNIT_0870_INVALID")
    return Unit0870Result(key=key, value=value)

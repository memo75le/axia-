from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0400Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0400Result:
    if not key:
        raise ValueError("E_UNIT_0400_INVALID")
    if not value:
        raise ValueError("E_UNIT_0400_INVALID")
    return Unit0400Result(key=key, value=value)

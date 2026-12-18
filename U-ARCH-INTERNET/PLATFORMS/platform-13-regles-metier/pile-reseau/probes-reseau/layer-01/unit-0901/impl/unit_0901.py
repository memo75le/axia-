from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0901Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0901Result:
    if not key:
        raise ValueError("E_UNIT_0901_INVALID")
    if not value:
        raise ValueError("E_UNIT_0901_INVALID")
    return Unit0901Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0834Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0834Result:
    if not key:
        raise ValueError("E_UNIT_0834_INVALID")
    if not value:
        raise ValueError("E_UNIT_0834_INVALID")
    return Unit0834Result(key=key, value=value)

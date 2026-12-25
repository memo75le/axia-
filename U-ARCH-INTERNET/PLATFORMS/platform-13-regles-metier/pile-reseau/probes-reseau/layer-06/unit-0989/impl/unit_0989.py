from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0989Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0989Result:
    if not key:
        raise ValueError("E_UNIT_0989_INVALID")
    if not value:
        raise ValueError("E_UNIT_0989_INVALID")
    return Unit0989Result(key=key, value=value)

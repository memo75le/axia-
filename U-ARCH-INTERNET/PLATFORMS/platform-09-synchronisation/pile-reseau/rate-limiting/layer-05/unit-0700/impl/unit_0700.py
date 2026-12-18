from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0700Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0700Result:
    if not key:
        raise ValueError("E_UNIT_0700_INVALID")
    if not value:
        raise ValueError("E_UNIT_0700_INVALID")
    return Unit0700Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0016Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0016Result:
    if not key:
        raise ValueError("E_UNIT_0016_INVALID")
    if not value:
        raise ValueError("E_UNIT_0016_INVALID")
    return Unit0016Result(key=key, value=value)

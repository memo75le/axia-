from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0851Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0851Result:
    if not key:
        raise ValueError("E_UNIT_0851_INVALID")
    if not value:
        raise ValueError("E_UNIT_0851_INVALID")
    return Unit0851Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0187Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0187Result:
    if not key:
        raise ValueError("E_UNIT_0187_INVALID")
    if not value:
        raise ValueError("E_UNIT_0187_INVALID")
    return Unit0187Result(key=key, value=value)

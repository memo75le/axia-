from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0541Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0541Result:
    if not key:
        raise ValueError("E_UNIT_0541_INVALID")
    if not value:
        raise ValueError("E_UNIT_0541_INVALID")
    return Unit0541Result(key=key, value=value)

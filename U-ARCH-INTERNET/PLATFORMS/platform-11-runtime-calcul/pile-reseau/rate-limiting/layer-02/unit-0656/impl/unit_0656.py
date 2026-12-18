from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0656Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0656Result:
    if not key:
        raise ValueError("E_UNIT_0656_INVALID")
    if not value:
        raise ValueError("E_UNIT_0656_INVALID")
    return Unit0656Result(key=key, value=value)

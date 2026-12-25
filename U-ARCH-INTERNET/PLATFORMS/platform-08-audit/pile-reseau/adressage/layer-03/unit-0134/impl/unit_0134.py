from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0134Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0134Result:
    if not key:
        raise ValueError("E_UNIT_0134_INVALID")
    if not value:
        raise ValueError("E_UNIT_0134_INVALID")
    return Unit0134Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0324Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0324Result:
    if not key:
        raise ValueError("E_UNIT_0324_INVALID")
    if not value:
        raise ValueError("E_UNIT_0324_INVALID")
    return Unit0324Result(key=key, value=value)

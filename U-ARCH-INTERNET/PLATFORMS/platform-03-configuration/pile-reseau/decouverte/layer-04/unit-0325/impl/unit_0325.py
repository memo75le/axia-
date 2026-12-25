from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0325Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0325Result:
    if not key:
        raise ValueError("E_UNIT_0325_INVALID")
    if not value:
        raise ValueError("E_UNIT_0325_INVALID")
    return Unit0325Result(key=key, value=value)

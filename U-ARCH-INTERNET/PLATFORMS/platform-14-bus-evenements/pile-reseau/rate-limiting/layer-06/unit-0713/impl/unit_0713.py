from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0713Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0713Result:
    if not key:
        raise ValueError("E_UNIT_0713_INVALID")
    if not value:
        raise ValueError("E_UNIT_0713_INVALID")
    return Unit0713Result(key=key, value=value)

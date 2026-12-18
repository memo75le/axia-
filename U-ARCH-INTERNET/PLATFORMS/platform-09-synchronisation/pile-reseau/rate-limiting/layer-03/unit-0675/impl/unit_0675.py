from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0675Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0675Result:
    if not key:
        raise ValueError("E_UNIT_0675_INVALID")
    if not value:
        raise ValueError("E_UNIT_0675_INVALID")
    return Unit0675Result(key=key, value=value)

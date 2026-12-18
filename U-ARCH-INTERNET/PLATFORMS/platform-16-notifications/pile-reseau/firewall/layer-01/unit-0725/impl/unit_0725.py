from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0725Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0725Result:
    if not key:
        raise ValueError("E_UNIT_0725_INVALID")
    if not value:
        raise ValueError("E_UNIT_0725_INVALID")
    return Unit0725Result(key=key, value=value)

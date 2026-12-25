from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0349Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0349Result:
    if not key:
        raise ValueError("E_UNIT_0349_INVALID")
    if not value:
        raise ValueError("E_UNIT_0349_INVALID")
    return Unit0349Result(key=key, value=value)

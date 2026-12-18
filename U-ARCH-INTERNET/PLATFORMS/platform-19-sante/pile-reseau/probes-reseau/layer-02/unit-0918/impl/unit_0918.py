from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0918Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0918Result:
    if not key:
        raise ValueError("E_UNIT_0918_INVALID")
    if not value:
        raise ValueError("E_UNIT_0918_INVALID")
    return Unit0918Result(key=key, value=value)

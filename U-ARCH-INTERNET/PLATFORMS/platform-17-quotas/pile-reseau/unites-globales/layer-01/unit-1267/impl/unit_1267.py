from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1267Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1267Result:
    if not key:
        raise ValueError("E_UNIT_1267_INVALID")
    if not value:
        raise ValueError("E_UNIT_1267_INVALID")
    return Unit1267Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1325Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1325Result:
    if not key:
        raise ValueError("E_UNIT_1325_INVALID")
    if not value:
        raise ValueError("E_UNIT_1325_INVALID")
    return Unit1325Result(key=key, value=value)

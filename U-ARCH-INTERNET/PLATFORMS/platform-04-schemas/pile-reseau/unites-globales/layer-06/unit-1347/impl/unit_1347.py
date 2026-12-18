from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1347Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1347Result:
    if not key:
        raise ValueError("E_UNIT_1347_INVALID")
    if not value:
        raise ValueError("E_UNIT_1347_INVALID")
    return Unit1347Result(key=key, value=value)

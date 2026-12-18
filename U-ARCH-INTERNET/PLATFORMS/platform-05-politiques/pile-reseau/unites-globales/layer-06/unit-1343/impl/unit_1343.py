from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1343Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1343Result:
    if not key:
        raise ValueError("E_UNIT_1343_INVALID")
    if not value:
        raise ValueError("E_UNIT_1343_INVALID")
    return Unit1343Result(key=key, value=value)

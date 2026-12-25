from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1338Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1338Result:
    if not key:
        raise ValueError("E_UNIT_1338_INVALID")
    if not value:
        raise ValueError("E_UNIT_1338_INVALID")
    return Unit1338Result(key=key, value=value)

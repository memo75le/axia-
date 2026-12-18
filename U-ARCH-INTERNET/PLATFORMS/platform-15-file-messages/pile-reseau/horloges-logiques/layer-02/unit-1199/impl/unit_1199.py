from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1199Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1199Result:
    if not key:
        raise ValueError("E_UNIT_1199_INVALID")
    if not value:
        raise ValueError("E_UNIT_1199_INVALID")
    return Unit1199Result(key=key, value=value)

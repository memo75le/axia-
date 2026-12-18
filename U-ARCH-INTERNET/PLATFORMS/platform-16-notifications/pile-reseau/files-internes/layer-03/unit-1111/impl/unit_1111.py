from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1111Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1111Result:
    if not key:
        raise ValueError("E_UNIT_1111_INVALID")
    if not value:
        raise ValueError("E_UNIT_1111_INVALID")
    return Unit1111Result(key=key, value=value)

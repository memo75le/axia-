from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1169Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1169Result:
    if not key:
        raise ValueError("E_UNIT_1169_INVALID")
    if not value:
        raise ValueError("E_UNIT_1169_INVALID")
    return Unit1169Result(key=key, value=value)

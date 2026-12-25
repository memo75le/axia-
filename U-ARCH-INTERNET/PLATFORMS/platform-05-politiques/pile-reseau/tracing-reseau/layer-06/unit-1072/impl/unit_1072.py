from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1072Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1072Result:
    if not key:
        raise ValueError("E_UNIT_1072_INVALID")
    if not value:
        raise ValueError("E_UNIT_1072_INVALID")
    return Unit1072Result(key=key, value=value)

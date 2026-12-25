from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1253Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1253Result:
    if not key:
        raise ValueError("E_UNIT_1253_INVALID")
    if not value:
        raise ValueError("E_UNIT_1253_INVALID")
    return Unit1253Result(key=key, value=value)

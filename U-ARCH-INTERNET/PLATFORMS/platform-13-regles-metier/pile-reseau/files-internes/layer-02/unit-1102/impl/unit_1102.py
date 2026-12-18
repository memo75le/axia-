from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1102Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1102Result:
    if not key:
        raise ValueError("E_UNIT_1102_INVALID")
    if not value:
        raise ValueError("E_UNIT_1102_INVALID")
    return Unit1102Result(key=key, value=value)

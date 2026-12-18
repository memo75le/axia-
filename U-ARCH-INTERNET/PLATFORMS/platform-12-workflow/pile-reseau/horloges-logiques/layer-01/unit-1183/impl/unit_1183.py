from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1183Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1183Result:
    if not key:
        raise ValueError("E_UNIT_1183_INVALID")
    if not value:
        raise ValueError("E_UNIT_1183_INVALID")
    return Unit1183Result(key=key, value=value)

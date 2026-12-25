from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1141Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1141Result:
    if not key:
        raise ValueError("E_UNIT_1141_INVALID")
    if not value:
        raise ValueError("E_UNIT_1141_INVALID")
    return Unit1141Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1227Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1227Result:
    if not key:
        raise ValueError("E_UNIT_1227_INVALID")
    if not value:
        raise ValueError("E_UNIT_1227_INVALID")
    return Unit1227Result(key=key, value=value)

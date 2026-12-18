from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1006Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1006Result:
    if not key:
        raise ValueError("E_UNIT_1006_INVALID")
    if not value:
        raise ValueError("E_UNIT_1006_INVALID")
    return Unit1006Result(key=key, value=value)

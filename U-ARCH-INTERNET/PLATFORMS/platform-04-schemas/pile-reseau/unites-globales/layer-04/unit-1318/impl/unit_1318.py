from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1318Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1318Result:
    if not key:
        raise ValueError("E_UNIT_1318_INVALID")
    if not value:
        raise ValueError("E_UNIT_1318_INVALID")
    return Unit1318Result(key=key, value=value)

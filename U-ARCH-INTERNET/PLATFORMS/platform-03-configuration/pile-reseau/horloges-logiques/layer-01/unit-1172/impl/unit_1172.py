from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1172Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1172Result:
    if not key:
        raise ValueError("E_UNIT_1172_INVALID")
    if not value:
        raise ValueError("E_UNIT_1172_INVALID")
    return Unit1172Result(key=key, value=value)

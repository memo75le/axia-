from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1093Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1093Result:
    if not key:
        raise ValueError("E_UNIT_1093_INVALID")
    if not value:
        raise ValueError("E_UNIT_1093_INVALID")
    return Unit1093Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1246Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1246Result:
    if not key:
        raise ValueError("E_UNIT_1246_INVALID")
    if not value:
        raise ValueError("E_UNIT_1246_INVALID")
    return Unit1246Result(key=key, value=value)

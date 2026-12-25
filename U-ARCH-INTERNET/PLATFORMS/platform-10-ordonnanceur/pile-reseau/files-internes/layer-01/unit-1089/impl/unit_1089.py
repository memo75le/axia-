from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1089Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1089Result:
    if not key:
        raise ValueError("E_UNIT_1089_INVALID")
    if not value:
        raise ValueError("E_UNIT_1089_INVALID")
    return Unit1089Result(key=key, value=value)

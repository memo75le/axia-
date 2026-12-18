from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1057Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1057Result:
    if not key:
        raise ValueError("E_UNIT_1057_INVALID")
    if not value:
        raise ValueError("E_UNIT_1057_INVALID")
    return Unit1057Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1240Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1240Result:
    if not key:
        raise ValueError("E_UNIT_1240_INVALID")
    if not value:
        raise ValueError("E_UNIT_1240_INVALID")
    return Unit1240Result(key=key, value=value)

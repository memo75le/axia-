from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1067Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1067Result:
    if not key:
        raise ValueError("E_UNIT_1067_INVALID")
    if not value:
        raise ValueError("E_UNIT_1067_INVALID")
    return Unit1067Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1077Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1077Result:
    if not key:
        raise ValueError("E_UNIT_1077_INVALID")
    if not value:
        raise ValueError("E_UNIT_1077_INVALID")
    return Unit1077Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1052Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1052Result:
    if not key:
        raise ValueError("E_UNIT_1052_INVALID")
    if not value:
        raise ValueError("E_UNIT_1052_INVALID")
    return Unit1052Result(key=key, value=value)

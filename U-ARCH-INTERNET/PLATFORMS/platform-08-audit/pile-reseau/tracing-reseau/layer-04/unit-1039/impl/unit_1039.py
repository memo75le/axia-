from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1039Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1039Result:
    if not key:
        raise ValueError("E_UNIT_1039_INVALID")
    if not value:
        raise ValueError("E_UNIT_1039_INVALID")
    return Unit1039Result(key=key, value=value)

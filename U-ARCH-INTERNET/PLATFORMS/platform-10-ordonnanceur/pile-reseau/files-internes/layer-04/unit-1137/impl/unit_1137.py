from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1137Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1137Result:
    if not key:
        raise ValueError("E_UNIT_1137_INVALID")
    if not value:
        raise ValueError("E_UNIT_1137_INVALID")
    return Unit1137Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1059Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1059Result:
    if not key:
        raise ValueError("E_UNIT_1059_INVALID")
    if not value:
        raise ValueError("E_UNIT_1059_INVALID")
    return Unit1059Result(key=key, value=value)

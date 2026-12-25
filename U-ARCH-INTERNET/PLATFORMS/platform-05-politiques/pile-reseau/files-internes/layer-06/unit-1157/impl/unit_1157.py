from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1157Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1157Result:
    if not key:
        raise ValueError("E_UNIT_1157_INVALID")
    if not value:
        raise ValueError("E_UNIT_1157_INVALID")
    return Unit1157Result(key=key, value=value)

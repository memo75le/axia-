from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1185Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1185Result:
    if not key:
        raise ValueError("E_UNIT_1185_INVALID")
    if not value:
        raise ValueError("E_UNIT_1185_INVALID")
    return Unit1185Result(key=key, value=value)

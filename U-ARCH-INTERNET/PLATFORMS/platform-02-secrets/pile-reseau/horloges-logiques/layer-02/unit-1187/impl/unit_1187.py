from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1187Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1187Result:
    if not key:
        raise ValueError("E_UNIT_1187_INVALID")
    if not value:
        raise ValueError("E_UNIT_1187_INVALID")
    return Unit1187Result(key=key, value=value)

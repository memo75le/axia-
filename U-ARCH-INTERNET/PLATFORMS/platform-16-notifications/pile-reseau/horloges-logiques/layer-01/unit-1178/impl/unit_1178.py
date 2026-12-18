from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1178Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1178Result:
    if not key:
        raise ValueError("E_UNIT_1178_INVALID")
    if not value:
        raise ValueError("E_UNIT_1178_INVALID")
    return Unit1178Result(key=key, value=value)

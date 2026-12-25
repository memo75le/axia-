from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1271Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1271Result:
    if not key:
        raise ValueError("E_UNIT_1271_INVALID")
    if not value:
        raise ValueError("E_UNIT_1271_INVALID")
    return Unit1271Result(key=key, value=value)

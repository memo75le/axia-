from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1316Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1316Result:
    if not key:
        raise ValueError("E_UNIT_1316_INVALID")
    if not value:
        raise ValueError("E_UNIT_1316_INVALID")
    return Unit1316Result(key=key, value=value)

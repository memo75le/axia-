from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1154Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1154Result:
    if not key:
        raise ValueError("E_UNIT_1154_INVALID")
    if not value:
        raise ValueError("E_UNIT_1154_INVALID")
    return Unit1154Result(key=key, value=value)

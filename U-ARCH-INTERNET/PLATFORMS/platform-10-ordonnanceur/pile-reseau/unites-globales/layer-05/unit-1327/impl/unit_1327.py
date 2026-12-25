from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1327Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1327Result:
    if not key:
        raise ValueError("E_UNIT_1327_INVALID")
    if not value:
        raise ValueError("E_UNIT_1327_INVALID")
    return Unit1327Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1313Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1313Result:
    if not key:
        raise ValueError("E_UNIT_1313_INVALID")
    if not value:
        raise ValueError("E_UNIT_1313_INVALID")
    return Unit1313Result(key=key, value=value)

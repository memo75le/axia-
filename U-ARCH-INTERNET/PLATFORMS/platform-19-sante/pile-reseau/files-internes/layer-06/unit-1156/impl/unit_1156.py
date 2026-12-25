from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1156Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1156Result:
    if not key:
        raise ValueError("E_UNIT_1156_INVALID")
    if not value:
        raise ValueError("E_UNIT_1156_INVALID")
    return Unit1156Result(key=key, value=value)

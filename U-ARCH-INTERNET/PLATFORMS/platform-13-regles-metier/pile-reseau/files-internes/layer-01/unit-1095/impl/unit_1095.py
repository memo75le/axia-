from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1095Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1095Result:
    if not key:
        raise ValueError("E_UNIT_1095_INVALID")
    if not value:
        raise ValueError("E_UNIT_1095_INVALID")
    return Unit1095Result(key=key, value=value)

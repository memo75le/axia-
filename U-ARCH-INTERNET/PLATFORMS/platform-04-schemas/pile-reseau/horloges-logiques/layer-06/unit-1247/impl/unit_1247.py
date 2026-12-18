from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1247Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1247Result:
    if not key:
        raise ValueError("E_UNIT_1247_INVALID")
    if not value:
        raise ValueError("E_UNIT_1247_INVALID")
    return Unit1247Result(key=key, value=value)

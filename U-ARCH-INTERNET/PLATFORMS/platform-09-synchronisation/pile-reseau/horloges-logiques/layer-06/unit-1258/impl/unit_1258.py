from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1258Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1258Result:
    if not key:
        raise ValueError("E_UNIT_1258_INVALID")
    if not value:
        raise ValueError("E_UNIT_1258_INVALID")
    return Unit1258Result(key=key, value=value)

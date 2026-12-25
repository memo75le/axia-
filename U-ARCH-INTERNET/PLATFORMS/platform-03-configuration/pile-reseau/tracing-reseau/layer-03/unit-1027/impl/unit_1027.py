from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1027Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1027Result:
    if not key:
        raise ValueError("E_UNIT_1027_INVALID")
    if not value:
        raise ValueError("E_UNIT_1027_INVALID")
    return Unit1027Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1047Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1047Result:
    if not key:
        raise ValueError("E_UNIT_1047_INVALID")
    if not value:
        raise ValueError("E_UNIT_1047_INVALID")
    return Unit1047Result(key=key, value=value)

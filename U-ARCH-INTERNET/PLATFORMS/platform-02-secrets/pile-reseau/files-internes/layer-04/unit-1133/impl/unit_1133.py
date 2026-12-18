from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1133Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1133Result:
    if not key:
        raise ValueError("E_UNIT_1133_INVALID")
    if not value:
        raise ValueError("E_UNIT_1133_INVALID")
    return Unit1133Result(key=key, value=value)

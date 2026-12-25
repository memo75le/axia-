from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1113Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1113Result:
    if not key:
        raise ValueError("E_UNIT_1113_INVALID")
    if not value:
        raise ValueError("E_UNIT_1113_INVALID")
    return Unit1113Result(key=key, value=value)

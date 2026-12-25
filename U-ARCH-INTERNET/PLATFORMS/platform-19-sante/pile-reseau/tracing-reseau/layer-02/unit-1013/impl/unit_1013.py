from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1013Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1013Result:
    if not key:
        raise ValueError("E_UNIT_1013_INVALID")
    if not value:
        raise ValueError("E_UNIT_1013_INVALID")
    return Unit1013Result(key=key, value=value)

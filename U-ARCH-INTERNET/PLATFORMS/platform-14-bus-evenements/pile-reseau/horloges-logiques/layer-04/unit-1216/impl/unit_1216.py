from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1216Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1216Result:
    if not key:
        raise ValueError("E_UNIT_1216_INVALID")
    if not value:
        raise ValueError("E_UNIT_1216_INVALID")
    return Unit1216Result(key=key, value=value)

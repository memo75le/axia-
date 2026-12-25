from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1231Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1231Result:
    if not key:
        raise ValueError("E_UNIT_1231_INVALID")
    if not value:
        raise ValueError("E_UNIT_1231_INVALID")
    return Unit1231Result(key=key, value=value)

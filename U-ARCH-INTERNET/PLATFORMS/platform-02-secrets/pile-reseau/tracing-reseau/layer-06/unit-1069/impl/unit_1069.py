from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1069Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1069Result:
    if not key:
        raise ValueError("E_UNIT_1069_INVALID")
    if not value:
        raise ValueError("E_UNIT_1069_INVALID")
    return Unit1069Result(key=key, value=value)

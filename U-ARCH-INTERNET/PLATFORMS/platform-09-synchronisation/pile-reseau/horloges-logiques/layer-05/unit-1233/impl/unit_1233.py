from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1233Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1233Result:
    if not key:
        raise ValueError("E_UNIT_1233_INVALID")
    if not value:
        raise ValueError("E_UNIT_1233_INVALID")
    return Unit1233Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1208Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1208Result:
    if not key:
        raise ValueError("E_UNIT_1208_INVALID")
    if not value:
        raise ValueError("E_UNIT_1208_INVALID")
    return Unit1208Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1189Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1189Result:
    if not key:
        raise ValueError("E_UNIT_1189_INVALID")
    if not value:
        raise ValueError("E_UNIT_1189_INVALID")
    return Unit1189Result(key=key, value=value)

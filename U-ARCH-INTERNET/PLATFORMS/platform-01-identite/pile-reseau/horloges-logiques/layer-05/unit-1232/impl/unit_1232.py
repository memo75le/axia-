from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1232Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1232Result:
    if not key:
        raise ValueError("E_UNIT_1232_INVALID")
    if not value:
        raise ValueError("E_UNIT_1232_INVALID")
    return Unit1232Result(key=key, value=value)

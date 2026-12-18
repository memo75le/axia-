from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1321Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1321Result:
    if not key:
        raise ValueError("E_UNIT_1321_INVALID")
    if not value:
        raise ValueError("E_UNIT_1321_INVALID")
    return Unit1321Result(key=key, value=value)

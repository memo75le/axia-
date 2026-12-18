from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1048Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1048Result:
    if not key:
        raise ValueError("E_UNIT_1048_INVALID")
    if not value:
        raise ValueError("E_UNIT_1048_INVALID")
    return Unit1048Result(key=key, value=value)

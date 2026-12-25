from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1028Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1028Result:
    if not key:
        raise ValueError("E_UNIT_1028_INVALID")
    if not value:
        raise ValueError("E_UNIT_1028_INVALID")
    return Unit1028Result(key=key, value=value)

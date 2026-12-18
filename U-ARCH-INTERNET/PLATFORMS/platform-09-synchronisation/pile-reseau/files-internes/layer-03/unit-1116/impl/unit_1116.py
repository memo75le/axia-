from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1116Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1116Result:
    if not key:
        raise ValueError("E_UNIT_1116_INVALID")
    if not value:
        raise ValueError("E_UNIT_1116_INVALID")
    return Unit1116Result(key=key, value=value)

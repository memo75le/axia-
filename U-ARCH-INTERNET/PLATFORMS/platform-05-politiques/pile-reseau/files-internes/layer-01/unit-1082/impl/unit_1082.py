from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1082Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1082Result:
    if not key:
        raise ValueError("E_UNIT_1082_INVALID")
    if not value:
        raise ValueError("E_UNIT_1082_INVALID")
    return Unit1082Result(key=key, value=value)

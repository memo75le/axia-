from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1092Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1092Result:
    if not key:
        raise ValueError("E_UNIT_1092_INVALID")
    if not value:
        raise ValueError("E_UNIT_1092_INVALID")
    return Unit1092Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1083Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1083Result:
    if not key:
        raise ValueError("E_UNIT_1083_INVALID")
    if not value:
        raise ValueError("E_UNIT_1083_INVALID")
    return Unit1083Result(key=key, value=value)

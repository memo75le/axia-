from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1301Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1301Result:
    if not key:
        raise ValueError("E_UNIT_1301_INVALID")
    if not value:
        raise ValueError("E_UNIT_1301_INVALID")
    return Unit1301Result(key=key, value=value)

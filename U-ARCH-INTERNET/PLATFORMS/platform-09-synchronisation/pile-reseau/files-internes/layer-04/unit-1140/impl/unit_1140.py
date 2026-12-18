from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1140Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1140Result:
    if not key:
        raise ValueError("E_UNIT_1140_INVALID")
    if not value:
        raise ValueError("E_UNIT_1140_INVALID")
    return Unit1140Result(key=key, value=value)

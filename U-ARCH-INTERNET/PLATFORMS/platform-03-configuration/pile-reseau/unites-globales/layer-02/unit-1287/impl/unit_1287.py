from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1287Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1287Result:
    if not key:
        raise ValueError("E_UNIT_1287_INVALID")
    if not value:
        raise ValueError("E_UNIT_1287_INVALID")
    return Unit1287Result(key=key, value=value)

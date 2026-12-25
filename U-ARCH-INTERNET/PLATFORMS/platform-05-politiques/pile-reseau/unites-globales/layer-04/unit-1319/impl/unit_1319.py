from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1319Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1319Result:
    if not key:
        raise ValueError("E_UNIT_1319_INVALID")
    if not value:
        raise ValueError("E_UNIT_1319_INVALID")
    return Unit1319Result(key=key, value=value)

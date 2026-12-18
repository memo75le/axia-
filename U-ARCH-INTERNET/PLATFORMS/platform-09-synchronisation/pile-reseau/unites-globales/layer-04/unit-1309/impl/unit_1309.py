from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1309Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1309Result:
    if not key:
        raise ValueError("E_UNIT_1309_INVALID")
    if not value:
        raise ValueError("E_UNIT_1309_INVALID")
    return Unit1309Result(key=key, value=value)

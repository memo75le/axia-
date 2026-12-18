from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1349Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1349Result:
    if not key:
        raise ValueError("E_UNIT_1349_INVALID")
    if not value:
        raise ValueError("E_UNIT_1349_INVALID")
    return Unit1349Result(key=key, value=value)

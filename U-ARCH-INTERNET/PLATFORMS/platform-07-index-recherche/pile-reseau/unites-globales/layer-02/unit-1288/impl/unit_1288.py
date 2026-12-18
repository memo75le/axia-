from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1288Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1288Result:
    if not key:
        raise ValueError("E_UNIT_1288_INVALID")
    if not value:
        raise ValueError("E_UNIT_1288_INVALID")
    return Unit1288Result(key=key, value=value)

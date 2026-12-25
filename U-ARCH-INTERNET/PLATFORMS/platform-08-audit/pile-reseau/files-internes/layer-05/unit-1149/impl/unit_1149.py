from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1149Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1149Result:
    if not key:
        raise ValueError("E_UNIT_1149_INVALID")
    if not value:
        raise ValueError("E_UNIT_1149_INVALID")
    return Unit1149Result(key=key, value=value)

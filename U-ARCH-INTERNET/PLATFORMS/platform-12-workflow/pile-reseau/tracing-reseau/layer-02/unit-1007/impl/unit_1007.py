from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1007Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1007Result:
    if not key:
        raise ValueError("E_UNIT_1007_INVALID")
    if not value:
        raise ValueError("E_UNIT_1007_INVALID")
    return Unit1007Result(key=key, value=value)

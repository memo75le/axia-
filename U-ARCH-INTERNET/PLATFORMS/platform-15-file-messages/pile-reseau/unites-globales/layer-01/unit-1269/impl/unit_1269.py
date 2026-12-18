from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1269Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1269Result:
    if not key:
        raise ValueError("E_UNIT_1269_INVALID")
    if not value:
        raise ValueError("E_UNIT_1269_INVALID")
    return Unit1269Result(key=key, value=value)

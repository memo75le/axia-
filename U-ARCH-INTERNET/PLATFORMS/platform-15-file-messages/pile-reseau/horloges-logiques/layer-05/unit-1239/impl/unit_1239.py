from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1239Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1239Result:
    if not key:
        raise ValueError("E_UNIT_1239_INVALID")
    if not value:
        raise ValueError("E_UNIT_1239_INVALID")
    return Unit1239Result(key=key, value=value)

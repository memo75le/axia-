from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1272Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1272Result:
    if not key:
        raise ValueError("E_UNIT_1272_INVALID")
    if not value:
        raise ValueError("E_UNIT_1272_INVALID")
    return Unit1272Result(key=key, value=value)

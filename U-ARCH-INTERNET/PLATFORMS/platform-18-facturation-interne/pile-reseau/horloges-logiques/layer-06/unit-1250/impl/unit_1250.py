from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1250Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1250Result:
    if not key:
        raise ValueError("E_UNIT_1250_INVALID")
    if not value:
        raise ValueError("E_UNIT_1250_INVALID")
    return Unit1250Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1248Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1248Result:
    if not key:
        raise ValueError("E_UNIT_1248_INVALID")
    if not value:
        raise ValueError("E_UNIT_1248_INVALID")
    return Unit1248Result(key=key, value=value)

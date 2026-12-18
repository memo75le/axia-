from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1299Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1299Result:
    if not key:
        raise ValueError("E_UNIT_1299_INVALID")
    if not value:
        raise ValueError("E_UNIT_1299_INVALID")
    return Unit1299Result(key=key, value=value)

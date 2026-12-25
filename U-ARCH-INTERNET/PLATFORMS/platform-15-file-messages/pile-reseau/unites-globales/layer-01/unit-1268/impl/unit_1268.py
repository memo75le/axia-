from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1268Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1268Result:
    if not key:
        raise ValueError("E_UNIT_1268_INVALID")
    if not value:
        raise ValueError("E_UNIT_1268_INVALID")
    return Unit1268Result(key=key, value=value)

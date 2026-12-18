from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1292Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1292Result:
    if not key:
        raise ValueError("E_UNIT_1292_INVALID")
    if not value:
        raise ValueError("E_UNIT_1292_INVALID")
    return Unit1292Result(key=key, value=value)

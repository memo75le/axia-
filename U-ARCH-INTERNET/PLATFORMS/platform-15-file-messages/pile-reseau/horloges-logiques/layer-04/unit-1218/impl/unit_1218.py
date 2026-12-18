from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1218Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1218Result:
    if not key:
        raise ValueError("E_UNIT_1218_INVALID")
    if not value:
        raise ValueError("E_UNIT_1218_INVALID")
    return Unit1218Result(key=key, value=value)

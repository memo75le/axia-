from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1317Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1317Result:
    if not key:
        raise ValueError("E_UNIT_1317_INVALID")
    if not value:
        raise ValueError("E_UNIT_1317_INVALID")
    return Unit1317Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1278Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1278Result:
    if not key:
        raise ValueError("E_UNIT_1278_INVALID")
    if not value:
        raise ValueError("E_UNIT_1278_INVALID")
    return Unit1278Result(key=key, value=value)

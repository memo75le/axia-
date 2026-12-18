from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1348Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1348Result:
    if not key:
        raise ValueError("E_UNIT_1348_INVALID")
    if not value:
        raise ValueError("E_UNIT_1348_INVALID")
    return Unit1348Result(key=key, value=value)

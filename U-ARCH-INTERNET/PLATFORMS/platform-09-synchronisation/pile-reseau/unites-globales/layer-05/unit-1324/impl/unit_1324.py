from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1324Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1324Result:
    if not key:
        raise ValueError("E_UNIT_1324_INVALID")
    if not value:
        raise ValueError("E_UNIT_1324_INVALID")
    return Unit1324Result(key=key, value=value)

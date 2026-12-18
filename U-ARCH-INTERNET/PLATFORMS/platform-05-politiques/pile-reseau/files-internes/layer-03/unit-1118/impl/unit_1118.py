from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1118Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1118Result:
    if not key:
        raise ValueError("E_UNIT_1118_INVALID")
    if not value:
        raise ValueError("E_UNIT_1118_INVALID")
    return Unit1118Result(key=key, value=value)

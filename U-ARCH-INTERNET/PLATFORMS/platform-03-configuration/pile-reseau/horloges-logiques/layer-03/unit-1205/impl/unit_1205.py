from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1205Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1205Result:
    if not key:
        raise ValueError("E_UNIT_1205_INVALID")
    if not value:
        raise ValueError("E_UNIT_1205_INVALID")
    return Unit1205Result(key=key, value=value)

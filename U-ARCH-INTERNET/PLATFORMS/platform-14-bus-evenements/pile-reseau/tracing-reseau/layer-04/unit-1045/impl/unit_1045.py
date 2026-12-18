from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1045Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1045Result:
    if not key:
        raise ValueError("E_UNIT_1045_INVALID")
    if not value:
        raise ValueError("E_UNIT_1045_INVALID")
    return Unit1045Result(key=key, value=value)

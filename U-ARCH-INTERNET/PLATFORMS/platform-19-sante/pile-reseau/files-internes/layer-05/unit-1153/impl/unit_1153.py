from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1153Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1153Result:
    if not key:
        raise ValueError("E_UNIT_1153_INVALID")
    if not value:
        raise ValueError("E_UNIT_1153_INVALID")
    return Unit1153Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1211Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1211Result:
    if not key:
        raise ValueError("E_UNIT_1211_INVALID")
    if not value:
        raise ValueError("E_UNIT_1211_INVALID")
    return Unit1211Result(key=key, value=value)

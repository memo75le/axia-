from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1051Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1051Result:
    if not key:
        raise ValueError("E_UNIT_1051_INVALID")
    if not value:
        raise ValueError("E_UNIT_1051_INVALID")
    return Unit1051Result(key=key, value=value)

from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1245Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1245Result:
    if not key:
        raise ValueError("E_UNIT_1245_INVALID")
    if not value:
        raise ValueError("E_UNIT_1245_INVALID")
    return Unit1245Result(key=key, value=value)

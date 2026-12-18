from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1308Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1308Result:
    if not key:
        raise ValueError("E_UNIT_1308_INVALID")
    if not value:
        raise ValueError("E_UNIT_1308_INVALID")
    return Unit1308Result(key=key, value=value)

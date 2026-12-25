from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1090Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1090Result:
    if not key:
        raise ValueError("E_UNIT_1090_INVALID")
    if not value:
        raise ValueError("E_UNIT_1090_INVALID")
    return Unit1090Result(key=key, value=value)

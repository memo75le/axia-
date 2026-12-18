from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1306Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1306Result:
    if not key:
        raise ValueError("E_UNIT_1306_INVALID")
    if not value:
        raise ValueError("E_UNIT_1306_INVALID")
    return Unit1306Result(key=key, value=value)

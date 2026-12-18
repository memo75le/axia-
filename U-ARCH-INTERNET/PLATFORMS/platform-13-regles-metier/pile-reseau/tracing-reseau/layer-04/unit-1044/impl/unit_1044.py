from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1044Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1044Result:
    if not key:
        raise ValueError("E_UNIT_1044_INVALID")
    if not value:
        raise ValueError("E_UNIT_1044_INVALID")
    return Unit1044Result(key=key, value=value)

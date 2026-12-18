from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1322Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1322Result:
    if not key:
        raise ValueError("E_UNIT_1322_INVALID")
    if not value:
        raise ValueError("E_UNIT_1322_INVALID")
    return Unit1322Result(key=key, value=value)

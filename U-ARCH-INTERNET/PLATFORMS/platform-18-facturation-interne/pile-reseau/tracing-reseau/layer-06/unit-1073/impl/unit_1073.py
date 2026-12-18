from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1073Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1073Result:
    if not key:
        raise ValueError("E_UNIT_1073_INVALID")
    if not value:
        raise ValueError("E_UNIT_1073_INVALID")
    return Unit1073Result(key=key, value=value)

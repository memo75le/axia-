from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1342Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1342Result:
    if not key:
        raise ValueError("E_UNIT_1342_INVALID")
    if not value:
        raise ValueError("E_UNIT_1342_INVALID")
    return Unit1342Result(key=key, value=value)

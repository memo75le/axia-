from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1117Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1117Result:
    if not key:
        raise ValueError("E_UNIT_1117_INVALID")
    if not value:
        raise ValueError("E_UNIT_1117_INVALID")
    return Unit1117Result(key=key, value=value)

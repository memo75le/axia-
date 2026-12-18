from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0578Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0578Result:
    if not key:
        raise ValueError("E_UNIT_0578_INVALID")
    if not value:
        raise ValueError("E_UNIT_0578_INVALID")
    return Unit0578Result(key=key, value=value)

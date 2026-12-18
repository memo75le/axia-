from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0116Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0116Result:
    if not key:
        raise ValueError("E_UNIT_0116_INVALID")
    if not value:
        raise ValueError("E_UNIT_0116_INVALID")
    return Unit0116Result(key=key, value=value)

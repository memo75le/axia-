from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1038Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1038Result:
    if not key:
        raise ValueError("E_UNIT_1038_INVALID")
    if not value:
        raise ValueError("E_UNIT_1038_INVALID")
    return Unit1038Result(key=key, value=value)

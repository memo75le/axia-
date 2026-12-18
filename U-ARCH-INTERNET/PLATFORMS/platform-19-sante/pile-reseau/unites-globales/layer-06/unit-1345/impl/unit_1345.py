from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1345Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1345Result:
    if not key:
        raise ValueError("E_UNIT_1345_INVALID")
    if not value:
        raise ValueError("E_UNIT_1345_INVALID")
    return Unit1345Result(key=key, value=value)

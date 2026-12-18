from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1097Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1097Result:
    if not key:
        raise ValueError("E_UNIT_1097_INVALID")
    if not value:
        raise ValueError("E_UNIT_1097_INVALID")
    return Unit1097Result(key=key, value=value)

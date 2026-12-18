from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1215Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1215Result:
    if not key:
        raise ValueError("E_UNIT_1215_INVALID")
    if not value:
        raise ValueError("E_UNIT_1215_INVALID")
    return Unit1215Result(key=key, value=value)

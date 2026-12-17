"""BioDock: Zero-dependency Lipinski Rule-of-5 ADME & drug-likeness filter."""
from typing import Dict, Any


def lipinski_pass(mw: float, logp: float, hbd: int, hba: int) -> Dict[str, Any]:
    violations = sum([mw > 500.0, logp > 5.0, hbd > 5, hba > 10])
    return {"drug_like": violations <= 1, "violations": violations}

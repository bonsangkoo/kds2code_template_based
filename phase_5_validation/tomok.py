"""
Minimal mock TOMOK framework for validation testing
"""

from typing import Dict, Any
from dataclasses import dataclass


@dataclass
class RuleUnitResult:
    """Result container for rule unit execution"""
    result_variables: Dict[str, Any]


class RuleUnit:
    """Base class for building code rules"""
    priority: int = 1
    acc_able: bool = False
    author: str = ""
    ref_code: str = ""
    ref_date: str = ""
    doc_date: str = ""
    title: str = ""


def rule_method(func):
    """Decorator for rule methods"""
    return func

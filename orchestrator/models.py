"""
Data models for formal proof orchestration and lemma tracking.
"""
from enum import Enum
from typing import List, Dict, Optional, Any
from pydantic import BaseModel, Field
import time


class GoalStatus(str, Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    VERIFIED = "VERIFIED"
    FAILED = "FAILED"
    BLOCKED = "BLOCKED"


class LemmaNode(BaseModel):
    id: str
    title: str
    description: str
    lean_code: str
    dependencies: List[str] = Field(default_factory=list)
    status: GoalStatus = GoalStatus.PENDING
    attempts: int = 0
    assigned_worker: Optional[str] = None
    proof_script: Optional[str] = None
    error_log: Optional[str] = None
    created_at: float = Field(default_factory=time.time)
    verified_at: Optional[float] = None


class TacticStep(BaseModel):
    tactic: str
    rationale: str
    score: float = 0.0


class VerificationResult(BaseModel):
    success: bool
    feedback: str
    diagnostics: List[Dict[str, Any]] = Field(default_factory=list)
    execution_time_ms: float = 0.0

"""
Dependency Directed Acyclic Graph (DAG) for lemma resolution.
"""
from typing import Dict, List, Optional
import networkx as nx
from .models import LemmaNode, GoalStatus


class LemmaDAG:
    def __init__(self):
        self.graph = nx.DiGraph()
        self.nodes: Dict[str, LemmaNode] = {}

    def add_lemma(self, lemma: LemmaNode):
        self.nodes[lemma.id] = lemma
        self.graph.add_node(lemma.id)
        for dep in lemma.dependencies:
            self.graph.add_edge(dep, lemma.id)

    def get_ready_lemmas(self) -> List[LemmaNode]:
        ready = []
        for lemma_id, lemma in self.nodes.items():
            if lemma.status != GoalStatus.PENDING:
                continue
            
            # Check if all dependencies are verified
            deps = list(self.graph.predecessors(lemma_id))
            if all(self.nodes[d].status == GoalStatus.VERIFIED for d in deps):
                ready.append(lemma)
        return ready

    def update_status(self, lemma_id: str, status: GoalStatus, proof: Optional[str] = None, error: Optional[str] = None):
        if lemma_id in self.nodes:
            node = self.nodes[lemma_id]
            node.status = status
            if proof:
                node.proof_script = proof
            if error:
                node.error_log = error

    def get_progress(self) -> Dict[str, int]:
        counts = {status.value: 0 for status in GoalStatus}
        for node in self.nodes.values():
            counts[node.status.value] += 1
        return counts

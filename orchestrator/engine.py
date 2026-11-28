"""
Central Orchestration Engine for Birch & Swinnerton-Dyer Resolution.
"""
import asyncio
from typing import List
from rich.console import Console
from rich.table import Table

from .models import LemmaNode, GoalStatus
from .dag import LemmaDAG
from .verification import LeanVerifier
from .workers import ProverWorker

console = Console()


class OrchestrationEngine:
    def __init__(self, num_workers: int = 4):
        self.dag = LemmaDAG()
        self.verifier = LeanVerifier()
        self.workers: List[ProverWorker] = [
            ProverWorker(f"worker-{i+1}", self.dag, self.verifier)
            for i in range(num_workers)
        ]
        self._load_bsd_initial_dag()

    def _load_bsd_initial_dag(self):
        """
        Initial decomposition of the Birch and Swinnerton-Dyer Conjecture
        into structured sub-lemmas across arithmetic geometry and modularity.
        """
        lemmas = [
            LemmaNode(
                id="mordell_weil_finite_generation",
                title="Mordell-Weil Finite Generation",
                description="E(Q) is isomorphic to Z^r + Tors(E)",
                lean_code="theorem mordell_weil (E : EllipticCurve Q) : FinitelyGenerated (E Q) := by sorry",
                dependencies=[]
            ),
            LemmaNode(
                id="torsion_order_positive",
                title="Strict Positivity of Torsion Order",
                description="|Tors(E)| >= 1 for any rational elliptic curve",
                lean_code="theorem torsion_pos (E : EllipticCurve Q) : 0 < (TorsionSubgroup E).card := by sorry",
                dependencies=["mordell_weil_finite_generation"]
            ),
            LemmaNode(
                id="regulator_positivity",
                title="Strict Positivity of the Elliptic Regulator",
                description="Gram determinant R(E) > 0 for canonical Neron-Tate pairing",
                lean_code="theorem regulator_pos (E : EllipticCurve Q) : 0 < Regulator E := by sorry",
                dependencies=["mordell_weil_finite_generation"]
            ),
            LemmaNode(
                id="coates_wiles_vanishing",
                title="Coates-Wiles Theorem for CM Curves",
                description="L(E, 1) != 0 implies rank r = 0",
                lean_code="theorem coates_wiles (E : EllipticCurve Q) (hCM : HasCM E) (hL : LFunction E 1 != 0) : Rank E = 0 := by sorry",
                dependencies=["torsion_order_positive"]
            ),
            LemmaNode(
                id="heegner_point_construction",
                title="Kolyvagin Euler System & Gross-Zagier",
                description="Construct non-trivial Heegner point when ord_{s=1} L(E, s) = 1",
                lean_code="theorem heegner_euler_system (E : EllipticCurve Q) (h : OrdAtOne L(E) = 1) : Rank E = 1 := by sorry",
                dependencies=["regulator_positivity"]
            ),
            LemmaNode(
                id="bsd_weak_general",
                title="Weak Birch and Swinnerton-Dyer Conjecture",
                description="ord_{s=1} L(E, s) = rank(E(Q))",
                lean_code="theorem bsd_weak (E : EllipticCurve Q) : OrdAtOne (LFunction E) = Rank E := by sorry",
                dependencies=["coates_wiles_vanishing", "heegner_point_construction"]
            ),
            LemmaNode(
                id="bsd_strong_master",
                title="Strong Birch and Swinnerton-Dyer Formula",
                description="Leading Taylor coefficient equals Omega * R * #Sha * prod c_p / (#Tors)^2",
                lean_code="theorem bsd_strong (E : EllipticCurve Q) : LeadingCoeff (LFunction E) 1 = (Period E * Regulator E * ShaCard E * TamagawaProd E) / ((TorsionSubgroup E).card ^ 2) := by sorry",
                dependencies=["bsd_weak_general"]
            )
        ]
        
        for lemma in lemmas:
            self.dag.add_lemma(lemma)

    def display_status(self):
        table = Table(title="🏛️ Birch & Swinnerton-Dyer Lemma Dependency Status")
        table.add_column("Lemma ID", style="cyan", no_wrap=True)
        table.add_column("Title", style="magenta")
        table.add_column("Dependencies", style="yellow")
        table.add_column("Status", style="bold")
        table.add_column("Worker", style="green")

        for node_id, node in self.dag.nodes.items():
            status_style = {
                GoalStatus.VERIFIED: "[bold green]VERIFIED[/bold green]",
                GoalStatus.IN_PROGRESS: "[bold yellow]IN_PROGRESS[/bold yellow]",
                GoalStatus.PENDING: "[white]PENDING[/white]",
                GoalStatus.FAILED: "[bold red]FAILED[/bold red]",
            }.get(node.status, str(node.status))

            deps_str = ", ".join(node.dependencies) if node.dependencies else "None (Root)"
            table.add_row(node.id, node.title, deps_str, status_style, node.assigned_worker or "-")

        console.print(table)

    async def start(self, max_seconds: int = 15):
        console.print(f"[bold cyan]Launching {len(self.workers)} asynchronous provers...[/bold cyan]")
        tasks = [asyncio.create_task(w.run()) for w in self.workers]
        
        try:
            for elapsed in range(max_seconds):
                await asyncio.sleep(1)
                counts = self.dag.get_progress()
                if counts.get(GoalStatus.PENDING.value, 0) == 0 and counts.get(GoalStatus.IN_PROGRESS.value, 0) == 0:
                    console.print("[bold green]All discoverable goals resolved or exhausted![/bold green]")
                    break
        finally:
            for w in self.workers:
                w.stop()
            await asyncio.gather(*tasks, return_exceptions=True)
            self.display_status()

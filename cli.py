#!/usr/bin/env python3
"""
CLI interface for the rgfedz Birch and Swinnerton-Dyer orchestration system.
"""
import sys
import argparse
import asyncio
from orchestrator.engine import OrchestrationEngine


def main():
    parser = argparse.ArgumentParser(description="rgfedz: Distributed AI Orchestrator for BSD Conjecture")
    subparsers = parser.add_subparsers(dest="command", help="Available sub-commands")

    # Command: status
    subparsers.add_parser("status", help="Display lemma DAG and current proof status")

    # Command: run
    run_parser = subparsers.add_parser("run", help="Launch worker pool orchestration")
    run_parser.add_argument("--workers", type=int, default=4, help="Number of worker agents (default: 4)")
    run_parser.add_argument("--duration", type=int, default=8, help="Run duration in seconds (default: 8)")

    args = parser.parse_args()

    engine = OrchestrationEngine(num_workers=getattr(args, "workers", 4))

    if args.command == "status":
        engine.display_status()
    elif args.command == "run":
        asyncio.run(engine.start(max_seconds=args.duration))
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
import argparse
from dataclasses import dataclass
from typing import List, Dict


@dataclass
class PrivacyPattern:
    name: str
    applies_to: List[str]
    stack: str
    notes: str


PATTERNS: Dict[str, List[PrivacyPattern]] = {
    "aztec": [
        PrivacyPattern(
            name="Shielded Payments",
            applies_to=["payments", "defi"],
            stack="ZK rollup, shielded pool, viewing keys",
            notes="Use private balances and encrypted notes for sender, receiver, and amount."
        ),
        PrivacyPattern(
            name="Private DeFi Position",
            applies_to=["defi"],
            stack="ZK circuit for equity, L2 settlement, public risk metrics",
            notes="Keep user positions private while publishing aggregate metrics for risk management."
        ),
        PrivacyPattern(
            name="Confidential Payroll",
            applies_to=["payments", "identity"],
            stack="Encrypted salary ledger, ZK range proofs",
            notes="Prove that salaries are within policy ranges without revealing exact numbers."
        ),
    ],
    "zama": [
        PrivacyPattern(
            name="Encrypted Analytics",
            applies_to=["analytics", "identity"],
            stack="FHE, encrypted data lake, key management service",
            notes="Run aggregate queries over encrypted user data without decrypting it."
        ),
        PrivacyPattern(
            name="Private Reputation Score",
            applies_to=["identity", "governance"],
            stack="FHE computation, on-chain commitment, off-chain results",
            notes="Compute a reputation score from encrypted inputs and publish only a bounded result."
        ),
        PrivacyPattern(
            name="FHE Oracle",
            applies_to=["defi", "analytics"],
            stack="FHE oracle network, threshold keys",
            notes="Allow oracles to process sensitive market or user data while preserving confidentiality."
        ),
    ],
    "soundness": [
        PrivacyPattern(
            name="Spec-First Governance",
            applies_to=["governance"],
            stack="Executable spec, formal model, on-chain reference implementation",
            notes="Model governance rules in a formal spec and generate tests directly from the model."
        ),
        PrivacyPattern(
            name="ZK Circuit Verification Pipeline",
            applies_to=["defi", "payments", "identity"],
            stack="Property-based tests, circuit equivalence checks, proof-of-soundness review",
            notes="Treat circuits as critical code with dedicated verification, invariants, and regression tests."
        ),
        PrivacyPattern(
            name="Threat-Model Reviews",
            applies_to=["payments", "defi", "identity", "governance", "analytics"],
            stack="Adversarial scenarios, formal assumptions catalog",
            notes="Document adversaries, capabilities, and assumptions before shipping any cryptographic feature."
        ),
    ],
}


USE_CASES = ["payments", "defi", "identity", "governance", "analytics"]


def normalize_use_case(value: str) -> str:
    v = value.strip().lower()
    for uc in USE_CASES:
        if v == uc or v in uc:
            return uc
    return v


def list_techs() -> None:
    print("Available technology tracks:")
    print("- aztec     : zk rollup style privacy")
    print("- zama      : FHE based computation")
    print("- soundness : formal correctness and protocol soundness")
    print("")
    print("Use --tech with one of these keys to focus recommendations.")


def list_use_cases() -> None:
    print("Known use cases:")
    for uc in USE_CASES:
        print(f"- {uc}")
    print("")
    print("You can still pass a custom value; it just may match fewer patterns.")


def select_patterns(
    use_case: str,
    tech: str | None,
) -> List[PrivacyPattern]:
    selected: List[PrivacyPattern] = []
    target_uc = normalize_use_case(use_case)

    tracks: Dict[str, List[PrivacyPattern]]
    if tech and tech in PATTERNS:
        tracks = {tech: PATTERNS[tech]}
    else:
        tracks = PATTERNS

    for patterns in tracks.values():
        for p in patterns:
            if target_uc in p.applies_to or target_uc == "any":
                selected.append(p)

    return selected


def print_patterns(
    patterns: List[PrivacyPattern],
    use_case: str,
    tech: str | None,
    verbose: bool,
) -> None:
    if not patterns:
        print("No matching privacy patterns found.")
        print("Try a more general use case like: payments, defi, identity, governance, analytics.")
        return

    scope_description = []
    scope_description.append(f"use case: {normalize_use_case(use_case)}")
    if tech:
        scope_description.append(f"tech: {tech}")
    print("web3_privacy_patterns - suggestion result")
    print("Scope:", ", ".join(scope_description))
    print("")

    if verbose:
        for i, p in enumerate(patterns, start=1):
            print(f"{i}. Pattern: {p.name}")
            print(f"   Stack: {p.stack}")
            print(f"   Notes: {p.notes}")
            print("")
    else:
        # Compute column widths for a simple table.
        name_w = max(len("Pattern"), max(len(p.name) for p in patterns))
        stack_w = max(len("Stack"), max(len(p.stack) for p in patterns))
        header = f"{'Pattern'.ljust(name_w)}  {'Stack'.ljust(stack_w)}  Notes"
        print(header)
        print("-" * len(header))
        for p in patterns:
            print(f"{p.name.ljust(name_w)}  {p.stack.ljust(stack_w)}  {p.notes}")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="web3_privacy_patterns",
        description=(
            "Suggest privacy and soundness design patterns for Web3 projects. "
            "Patterns are inspired by ecosystems such as Aztec, Zama, and "
            "soundness-focused research labs."
        ),
    )
    parser.add_argument(
        "--use-case",
        type=str,
        default="payments",
        help="Target use case (payments, defi, identity, governance, analytics, or custom).",
    )
    parser.add_argument(
        "--tech",
        type=str,
        choices=["aztec", "zama", "soundness"],
        help="Focus on patterns from a specific technology track.",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Print a more verbose multi-line description for each pattern.",
    )
    parser.add_argument(
        "--list-tech",
        action="store_true",
        help="List all available technology tracks.",
    )
    parser.add_argument(
        "--list-use-cases",
        action="store_true",
        help="List known use cases.",
    )

    args = parser.parse_args()

    if args.list_tech:
        list_techs()
        return

    if args.list_use_cases:
        list_use_cases()
        return

    patterns = select_patterns(args.use_case, args.tech)
    print_patterns(patterns, args.use_case, args.tech, args.verbose)


if __name__ == "__main__":
    main()

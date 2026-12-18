#!/usr/bin/env python3
"""
Doctor CLI - Environment & Tool Diagnostic Tool for Forge Next.

Checks system PATH executable presence across key categories (audio, Claude, design, 3D, dev)
and MCP Python package availability using Python standard library only.

No subprocess calls, no network calls, and no file paths or secret values are printed.
"""

import argparse
import importlib.util
import json
import os
import shutil
import sys
import unittest
from typing import Dict, List, Any

# Categories for PATH executable checks (no git included)
CATEGORIES: Dict[str, List[str]] = {
    "audio": ["ffmpeg", "ffprobe", "sox", "audacity"],
    "Claude": ["claude", "claude-code", "claude-cli"],
    "design": ["figma", "inkscape", "gimp", "imagemagick", "convert", "krita"],
    "3D": ["blender", "freecad", "meshlab", "openscad"],
    "dev": ["python", "python3", "node", "npm", "pnpm", "bun", "docker", "make"],
}

# Python packages to check for MCP ecosystem
MCP_PACKAGES: List[str] = [
    "mcp",
    "fastmcp",
    "mcp_server",
]

# Explanation message: Presence is not connectivity
CONNECTIVITY_DISCLAIMER: str = (
    "Note: Local program or package presence in PATH/environment confirms installation only.\n"
    "It does not imply network connectivity, API key validity, backend server reachability,\n"
    "or runtime authorization."
)


def check_program_presence(program_name: str) -> bool:
    """
    Checks if a program binary is present in system PATH.
    Uses pure stdlib path lookup without executing any subprocesses.
    Returns True if found, False otherwise.
    """
    if not program_name or not isinstance(program_name, str):
        return False
    return shutil.which(program_name) is not None


def check_package_presence(package_name: str) -> bool:
    """
    Checks if a Python package or module is available in the environment.
    Uses importlib.util.find_spec without importing or executing external code.
    Returns True if package spec is found, False otherwise.
    """
    if not package_name or not isinstance(package_name, str):
        return False
    try:
        spec = importlib.util.find_spec(package_name)
        return spec is not None
    except (ImportError, ValueError, AttributeError, ModuleNotFoundError):
        return False


def run_diagnostics(categories: Dict[str, List[str]] = None, mcp_packages: List[str] = None) -> Dict[str, Any]:
    """
    Runs full diagnostic check for PATH programs and MCP packages.
    Returns dictionary with presence statuses and summary counts.
    Ensures NO file paths or secrets are included in the results.
    """
    if categories is None:
        categories = CATEGORIES
    if mcp_packages is None:
        mcp_packages = MCP_PACKAGES

    results = {
        "categories": {},
        "mcp_packages": {},
        "summary": {
            "programs_found": 0,
            "programs_missing": 0,
            "mcp_found": 0,
            "mcp_missing": 0,
        }
    }

    for cat_name, programs in categories.items():
        results["categories"][cat_name] = {}
        for prog in programs:
            present = check_program_presence(prog)
            results["categories"][cat_name][prog] = present
            if present:
                results["summary"]["programs_found"] += 1
            else:
                results["summary"]["programs_missing"] += 1

    for pkg in mcp_packages:
        present = check_package_presence(pkg)
        results["mcp_packages"][pkg] = present
        if present:
            results["summary"]["mcp_found"] += 1
        else:
            results["summary"]["mcp_missing"] += 1

    return results


def format_report(diagnostics: Dict[str, Any]) -> str:
    """
    Formats diagnostics into a clean CLI string report.
    Guarantees no file paths or secrets are printed.
    """
    lines = []
    lines.append("=== Forge Next Environment Doctor ===")
    lines.append("")

    for cat_name, programs in diagnostics.get("categories", {}).items():
        lines.append(f"[{cat_name.upper()}]")
        for prog, present in programs.items():
            status = "PRESENT" if present else "MISSING"
            lines.append(f"  [{status}] {prog}")
        lines.append("")

    lines.append("[MCP PACKAGES]")
    for pkg, present in diagnostics.get("mcp_packages", {}).items():
        status = "AVAILABLE" if present else "UNAVAILABLE"
        lines.append(f"  [{status}] {pkg}")
    lines.append("")

    summary = diagnostics.get("summary", {})
    lines.append("[SUMMARY]")
    lines.append(f"  Programs: {summary.get('programs_found', 0)} present, {summary.get('programs_missing', 0)} missing")
    lines.append(f"  MCP Packages: {summary.get('mcp_found', 0)} available, {summary.get('mcp_missing', 0)} unavailable")
    lines.append("")

    lines.append("[NOTICE]")
    lines.append(CONNECTIVITY_DISCLAIMER)

    return "\n".join(lines)


class TestDoctor(unittest.TestCase):
    """
    Unit tests to verify present and missing program/package checks,
    output formatting, absence of file paths/secrets, and explanation note.
    """

    def test_program_presence_present(self):
        """Test checking a program that is known to exist on standard Python platforms."""
        python_exe = os.path.basename(sys.executable)
        self.assertTrue(check_program_presence(python_exe))

    def test_program_presence_missing(self):
        """Test checking a non-existent program name."""
        self.assertFalse(check_program_presence("non_existent_program_xyz_98765"))

    def test_package_presence_present(self):
        """Test checking a standard Python package known to exist."""
        self.assertTrue(check_package_presence("sys"))
        self.assertTrue(check_package_presence("os"))
        self.assertTrue(check_package_presence("json"))

    def test_package_presence_missing(self):
        """Test checking a non-existent package name."""
        self.assertFalse(check_package_presence("non_existent_package_abc_12345"))

    def test_diagnostics_structure(self):
        """Verify diagnostics dictionary structure and counts."""
        diag = run_diagnostics(
            categories={"test_cat": ["non_existent_cmd_123"]},
            mcp_packages=["non_existent_pkg_123"]
        )
        self.assertIn("categories", diag)
        self.assertIn("mcp_packages", diag)
        self.assertEqual(diag["summary"]["programs_missing"], 1)
        self.assertEqual(diag["summary"]["mcp_missing"], 1)

    def test_report_no_paths_or_secrets(self):
        """Verify report output contains no directory paths (slashes) or system environment secrets."""
        diag = run_diagnostics()
        report = format_report(diag)

        # Ensure disclaimer is included
        self.assertIn("connectivity", report.lower())

        # Ensure no absolute paths like /usr/bin or C:\ are in program/package status lines
        report_lines = report.splitlines()
        for line in report_lines:
            if line.startswith("  ["):
                self.assertNotIn("/", line)
                self.assertNotIn("\\", line)

    def test_explanation_presence_not_connectivity(self):
        """Verify the report explicitly explains that presence does not mean connectivity."""
        diag = run_diagnostics()
        report = format_report(diag)
        self.assertIn("presence", report.lower())
        self.assertIn("connectivity", report.lower())

    def test_no_git_category_or_checks(self):
        """Verify git is omitted from CATEGORIES."""
        self.assertNotIn("git", CATEGORIES)
        for progs in CATEGORIES.values():
            self.assertNotIn("git", progs)


def main():
    parser = argparse.ArgumentParser(description="Forge Next Environment Doctor CLI")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format")
    parser.add_argument("--test", action="store_true", help="Run internal unit tests")
    parser.add_argument("--category", type=str, help="Filter by specific category name")

    args = parser.parse_args()

    if args.test:
        suite = unittest.TestLoader().loadTestsFromTestCase(TestDoctor)
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        sys.exit(0 if result.wasSuccessful() else 1)

    categories = CATEGORIES
    if args.category:
        if args.category in CATEGORIES:
            categories = {args.category: CATEGORIES[args.category]}
        else:
            print(f"Error: Unknown category '{args.category}'. Available categories: {', '.join(CATEGORIES.keys())}", file=sys.stderr)
            sys.exit(1)

    diag = run_diagnostics(categories=categories)

    if args.json:
        diag["notice"] = CONNECTIVITY_DISCLAIMER
        print(json.dumps(diag, indent=2))
    else:
        print(format_report(diag))


if __name__ == "__main__":
    main()

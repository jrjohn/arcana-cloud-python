#!/usr/bin/env python3
"""Fix coverage.xml for SonarQube compatibility.

SonarQube's Cobertura parser rejects:
1. <line number="0"> entries (invalid line number)
2. Line numbers that exceed the actual file's line count

Usage: fix_coverage.py <coverage.xml> <source_root>
"""
import os
import sys
import defusedxml.ElementTree as ET


def count_lines(filepath: str) -> int:
    """Count actual lines in a file."""
    try:
        with open(filepath, encoding="utf-8", errors="replace") as f:
            return sum(1 for _ in f)
    except OSError:
        return 0


def resolve_path(filename: str, source_root: str) -> int:
    """Try multiple path strategies to find the file and return its line count."""
    candidates = [
        # Strategy 1: direct join (filename relative to source_root)
        os.path.join(source_root, filename),
        # Strategy 2: filename is absolute
        filename,
        # Strategy 3: strip first path component (e.g. strip "app/" prefix)
        os.path.join(source_root, *filename.split(os.sep)[1:]),
        # Strategy 4: filename relative to cwd
        filename,
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            return count_lines(path)
    return 0


def _is_line_invalid(line_elem, max_lines: int) -> bool:
    """Return True if the line element has an invalid or out-of-range number."""
    try:
        n = int(line_elem.get("number", "0"))
    except ValueError:
        return True
    return n <= 0 or (max_lines > 0 and n > max_lines)


def _collect_invalid_lines(lines_elem, max_lines: int) -> list:
    """Return line elements that should be removed from a <lines> block."""
    return [line for line in lines_elem.findall("line")
            if _is_line_invalid(line, max_lines)]


def _process_class(cls, source_root: str) -> int:
    """Remove invalid line entries from a <class> element; return count removed."""
    filename = cls.get("filename", "")
    if not filename:
        return 0
    lines_elem = cls.find("lines")
    if lines_elem is None:
        return 0
    max_lines = resolve_path(filename, source_root)
    to_remove = _collect_invalid_lines(lines_elem, max_lines)
    for line in to_remove:
        lines_elem.remove(line)
    return len(to_remove)


def fix_coverage_xml(xml_path: str, source_root: str) -> None:
    tree = ET.parse(xml_path)
    root = tree.getroot()

    total_removed = sum(
        _process_class(cls, source_root)
        for cls in root.findall(".//class")
    )

    if total_removed:
        print(f"fix_coverage.py: removed {total_removed} invalid line entries", flush=True)

    tree.write(xml_path, encoding="unicode", xml_declaration=True)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} <coverage.xml> <source_root>")
        sys.exit(1)

    # Change to source_root so relative paths work
    os.chdir(sys.argv[2])
    fix_coverage_xml(sys.argv[1], sys.argv[2])

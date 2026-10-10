#!/usr/bin/env bash
set -euo pipefail

cmd="${1:-test}"

case "$cmd" in
  test)
    python3 tests/test_conformance.py
    ;;
  check)
    python3 standard/conformance.py --help > /dev/null
    echo "Conformance check PASS"
    ;;
  *)
    echo "Usage: ./project.sh [test|check]"
    exit 1
    ;;
esac

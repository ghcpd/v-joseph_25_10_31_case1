#!/bin/bash

# run_tests.sh - User Management System Test Runner
# This script activates the virtual environment and runs the test suite.

set -e  # Exit on error

echo "=========================================="
echo "User Management System - Test Runner"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Error: Virtual environment not found!"
    echo "Please run setup.sh first to create the virtual environment."
    exit 1
fi

# Activate virtual environment
echo "[1/3] Activating virtual environment..."
# Detect OS and activate accordingly
if [ -f ".venv/Scripts/activate" ]; then
    # Windows (Git Bash)
    source .venv/Scripts/activate
elif [ -f ".venv/bin/activate" ]; then
    # Linux/Mac
    source .venv/bin/activate
else
    echo "  Error: Cannot find activation script"
    exit 1
fi
echo "  ✓ Virtual environment activated"
echo ""

# Check if pytest is installed
echo "[2/3] Checking for pytest..."

# Detect python command
if command -v python3 &> /dev/null; then
    PYTHON_CMD=python3
elif command -v python &> /dev/null; then
    PYTHON_CMD=python
else
    echo "  Error: Python not found"
    exit 1
fi

if $PYTHON_CMD -c "import pytest" 2>/dev/null; then
    echo "  ✓ pytest is installed"
else
    echo "  ℹ pytest not found. Installing pytest..."
    pip install pytest
    echo "  ✓ pytest installed"
fi
echo ""

# Run tests
echo "[3/3] Running tests..."
echo ""
echo "=========================================="

# Run pytest with verbose output and summary
$PYTHON_CMD -m pytest test_files/test_user_management.py -v --tb=short

TEST_RESULT=$?

echo "=========================================="
echo ""

if [ $TEST_RESULT -eq 0 ]; then
    echo "✓ All tests passed!"
    echo ""
    echo "Test Summary:"
    echo "  - User creation: ✓"
    echo "  - User retrieval: ✓"
    echo "  - Roles handling: ✓"
    echo "  - Error handling: ✓"
    echo "  - Return types: ✓"
    echo ""
    exit 0
else
    echo "✗ Some tests failed!"
    echo ""
    echo "Please review the test output above for details."
    echo "Common issues:"
    echo "  - Ensure user_management.py is in the project root"
    echo "  - Check that all functions (create_user, get_user, init_database) exist"
    echo "  - Verify return types match expected values"
    echo ""
    exit 1
fi

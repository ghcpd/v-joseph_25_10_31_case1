#!/bin/bash

# setup.sh - User Management System Setup Script
# This script creates a virtual environment, installs dependencies,
# and runs a verification test.

set -e  # Exit on error

echo "=========================================="
echo "User Management System - Setup Script"
echo "=========================================="
echo ""

# Step 1: Create virtual environment
echo "[1/4] Creating virtual environment..."
if [ -d ".venv" ]; then
    echo "  Virtual environment already exists. Skipping creation."
else
    python3 -m venv .venv
    echo "  ✓ Virtual environment created"
fi
echo ""

# Step 2: Activate virtual environment
echo "[2/4] Activating virtual environment..."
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

# Step 3: Install dependencies (if any)
echo "[3/4] Installing dependencies..."
if [ -f "requirements.txt" ]; then
    # Check if requirements file has actual packages
    if grep -v '^#' requirements.txt | grep -v '^$' > /dev/null 2>&1; then
        pip install -r requirements.txt
        echo "  ✓ Dependencies installed"
    else
        echo "  ℹ No dependencies to install (requirements.txt is empty or comments only)"
    fi
else
    echo "  ℹ No requirements.txt found. Skipping dependency installation."
fi
echo ""

# Step 4: Run verification script
echo "[4/4] Running verification test..."

# Detect python command
if command -v python3 &> /dev/null; then
    PYTHON_CMD=python3
elif command -v python &> /dev/null; then
    PYTHON_CMD=python
else
    echo "  Error: Python not found"
    exit 1
fi

cat > verify_setup.py << 'EOF'
#!/usr/bin/env python3
"""Verification script to ensure user_management module works correctly."""

from user_management import create_user, get_user, init_database

def verify_setup():
    """Run basic verification tests."""
    print("  Testing user_management module...")
    
    # Initialize clean database
    init_database()
    
    # Test 1: Create user
    try:
        result = create_user("testuser", "testpass123", roles=["admin"])
        assert result == True, "create_user should return True"
        print("    ✓ User creation works")
    except Exception as e:
        print(f"    ✗ User creation failed: {e}")
        return False
    
    # Test 2: Retrieve user
    try:
        user = get_user("testuser")
        assert user is not None, "User should exist"
        assert user['password'] == "testpass123", "Password should match"
        assert user['roles'] == ["admin"], "Roles should match"
        print("    ✓ User retrieval works")
    except Exception as e:
        print(f"    ✗ User retrieval failed: {e}")
        return False
    
    # Test 3: Non-existent user
    try:
        user = get_user("nonexistent")
        assert user is None, "Non-existent user should return None"
        print("    ✓ Non-existent user handling works")
    except Exception as e:
        print(f"    ✗ Non-existent user test failed: {e}")
        return False
    
    # Test 4: Duplicate user error
    try:
        create_user("testuser", "anotherpass")
        print("    ✗ Duplicate user should raise ValueError")
        return False
    except ValueError as e:
        if "already exists" in str(e):
            print("    ✓ Duplicate user detection works")
        else:
            print(f"    ✗ Unexpected error message: {e}")
            return False
    
    # Test 5: Empty username/password
    try:
        create_user("", "password")
        print("    ✗ Empty username should raise ValueError")
        return False
    except ValueError as e:
        if "required" in str(e):
            print("    ✓ Input validation works")
        else:
            print(f"    ✗ Unexpected error message: {e}")
            return False
    
    print("")
    print("  ✓ All verification tests passed!")
    return True

if __name__ == "__main__":
    import sys
    success = verify_setup()
    sys.exit(0 if success else 1)
EOF

$PYTHON_CMD verify_setup.py
VERIFY_RESULT=$?

# Clean up verification script
rm verify_setup.py

echo ""
if [ $VERIFY_RESULT -eq 0 ]; then
    echo "=========================================="
    echo "✓ Setup completed successfully!"
    echo "=========================================="
    echo ""
    echo "Next steps:"
    echo "  1. Activate the virtual environment:"
    echo "     - Linux/Mac: source .venv/bin/activate"
    echo "     - Windows (Git Bash): source .venv/Scripts/activate"
    echo "     - Windows (PowerShell): .venv\\Scripts\\Activate.ps1"
    echo ""
    echo "  2. Start using the user management system:"
    echo "     python -c \"from user_management import create_user, get_user; create_user('alice', 'pass123'); print(get_user('alice'))\""
    echo ""
    echo "  3. Run tests:"
    echo "     bash run_tests.sh"
    echo ""
    echo "  4. Read corrected_readme.md for complete documentation"
    echo ""
    exit 0
else
    echo "=========================================="
    echo "✗ Setup verification failed!"
    echo "=========================================="
    echo ""
    echo "Please check the error messages above and:"
    echo "  1. Ensure user_management.py exists in this directory"
    echo "  2. Ensure Python 3.8+ is installed"
    echo "  3. Check file permissions"
    echo ""
    exit 1
fi

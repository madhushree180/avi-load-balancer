#!/usr/bin/env python3
"""
Quick fix script to replace all Unicode symbols with ASCII equivalents
Run this to fix Windows encoding issues
"""

import os
import sys

def fix_file(filepath, replacements):
    """Replace Unicode characters in a file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        modified = False
        for old, new in replacements.items():
            if old in content:
                content = content.replace(old, new)
                modified = True
        
        if modified:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✓ Fixed: {filepath}")
            return True
        else:
            print(f"  Skipped: {filepath} (no changes needed)")
            return False
    except Exception as e:
        print(f"✗ Error in {filepath}: {e}")
        return False

def main():
    # Define replacements
    replacements = {
        '✓': '[OK]',
        '✗': '[FAIL]',
        '⚠': '[WARN]',
        '❌': '[ERROR]',
        '⚡': '[FAST]',
        '🎯': '[TARGET]',
    }
    
    # Files to fix
    files_to_fix = [
        'core/test_executor.py',
        'main.py',
    ]
    
    print("Fixing Unicode characters for Windows compatibility...")
    print("=" * 60)
    
    fixed_count = 0
    for filepath in files_to_fix:
        if os.path.exists(filepath):
            if fix_file(filepath, replacements):
                fixed_count += 1
        else:
            print(f"  Not found: {filepath}")
    
    print("=" * 60)
    print(f"\nFixed {fixed_count} file(s)")
    print("\nYou can now run: python main.py")
    
    return 0 if fixed_count > 0 else 1

if __name__ == '__main__':
    sys.exit(main())
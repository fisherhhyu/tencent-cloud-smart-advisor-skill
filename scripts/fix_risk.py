#!/usr/bin/env python3
"""
Execute a tccli command to fix a specific risk.

Usage:
    python3 fix_risk.py --risk-id RISK_ID --command "tccli <command> [options]"

This script validates and executes tccli commands with logging.

⚠️ SAFETY: Always get user confirmation before running this script!
"""

import os
import sys
import json
import argparse
import subprocess
from datetime import datetime


def validate_tccli_command(command):
    """
    Validate that the command is a tccli command.

    Args:
        command (str): The command to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if not command.startswith('tccli '):
        return False

    # Check for dangerous operations
    dangerous_keywords = ['rm', 'delete', 'drop', '--force', '-f']
    cmd_lower = command.lower()

    # Allow tccli delete operations but add extra warning
    if any(keyword in cmd_lower for keyword in ['delete', 'terminate']):
        print("⚠️  WARNING: This command will delete or terminate resources.")
        print("   Please verify the resource ID carefully before proceeding.")
        confirmation = input("   Type 'CONFIRM' to proceed: ")
        if confirmation != 'CONFIRM':
            print("Operation cancelled.")
            return False

    return True


def execute_command(command, dry_run=False):
    """
    Execute a shell command and return the result.

    Args:
        command (str): The command to execute
        dry_run (bool): If True, only print the command without executing

    Returns:
        dict: Result with status, stdout, stderr, and returncode
    """
    result = {
        'command': command,
        'timestamp': datetime.now().isoformat(),
        'status': 'pending',
        'stdout': '',
        'stderr': '',
        'returncode': None
    }

    if dry_run:
        result['status'] = 'dry_run'
        print(f"[DRY RUN] Would execute: {command}")
        return result

    print(f"[EXECUTING] {command}")

    try:
        process = subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True
        )

        stdout, stderr = process.communicate()
        result['stdout'] = stdout
        result['stderr'] = stderr
        result['returncode'] = process.returncode

        if process.returncode == 0:
            result['status'] = 'success'
            print("[SUCCESS] Command executed successfully")
            if stdout:
                print(f"  Output: {stdout.strip()}")
        else:
            result['status'] = 'failed'
            print(f"[FAILED] Command failed with return code {process.returncode}")
            if stderr:
                print(f"  Error: {stderr.strip()}")

    except Exception as e:
        result['status'] = 'error'
        result['stderr'] = str(e)
        print(f"[ERROR] Exception occurred: {e}")

    return result


def log_action(risk_id, command, result):
    """
    Log the remediation action to a file.

    Args:
        risk_id (str): The risk ID being fixed
        command (str): The command executed
        result (dict): The result of the command
    """
    log_file = "risk_fixes.log"

    log_entry = {
        'risk_id': risk_id,
        'command': command,
        'result': result
    }

    try:
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')
        print(f"[LOGGED] Action logged to {log_file}")
    except Exception as e:
        print(f"[WARNING] Failed to log action: {e}")


def main():
    parser = argparse.ArgumentParser(
        description='Execute tccli command to fix a specific risk',
        epilog='⚠️  Always get user confirmation before running this script!'
    )
    parser.add_argument('--risk-id', required=True, help='The risk ID being fixed (for logging)')
    parser.add_argument('--command', required=True, help='The tccli command to execute')
    parser.add_argument('--dry-run', action='store_true', help='Print command without executing')
    parser.add_argument('--no-log', action='store_true', help='Skip logging to file')
    parser.add_argument('--json', action='store_true', help='Output result as JSON')

    args = parser.parse_args()

    # Validate command
    if not validate_tccli_command(args.command):
        print("Error: Invalid tccli command")
        sys.exit(1)

    print(f"\n{'='*60}")
    print(f"Risk Fix Action - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    print(f"Risk ID:    {args.risk_id}")
    print(f"Command:    {args.command}")
    print(f"{'='*60}\n")

    # Confirm before executing (unless dry-run)
    if not args.dry_run:
        confirmation = input("Execute this command? (yes/no): ").strip().lower()
        if confirmation != 'yes':
            print("Operation cancelled by user.")
            sys.exit(0)

    # Execute command
    result = execute_command(args.command, dry_run=args.dry_run)

    # Log the action
    if not args.no_log and not args.dry_run:
        log_action(args.risk_id, args.command, result)

    # Output result
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))

    # Exit with appropriate code
    if result['status'] == 'success':
        print(f"\n✅ Successfully fixed risk {args.risk_id}")
        sys.exit(0)
    else:
        print(f"\n❌ Failed to fix risk {args.risk_id}")
        sys.exit(1)


if __name__ == '__main__':
    main()

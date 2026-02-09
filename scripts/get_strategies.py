#!/usr/bin/env python3
"""
Get inspection strategies (rules) from Tencent Cloud Smart Advisor.

Usage:
    python3 get_strategies.py [--region REGION] [--group-id GROUP_ID] [--level LEVEL]

Environment Variables:
    TENCENTCLOUD_SECRET_ID: Your Tencent Cloud Secret ID
    TENCENTCLOUD_SECRET_KEY: Your Tencent Cloud Secret Key
    TENCENTCLOUD_REGION: Default region (e.g., ap-guangzhou)
"""

import os
import sys
import json
import argparse
from datetime import datetime

try:
    from tencentcloud.common import credential
    from tencentcloud.common.profile.client_profile import ClientProfile
    from tencentcloud.common.profile.http_profile import HttpProfile
    from tencentcloud.advisor.v20200721 import advisor_client, models
except ImportError:
    print("Error: tencentcloud SDK not installed. Install with:")
    print("  pip3 install tencentcloud-sdk-python")
    sys.exit(1)


def get_credentials():
    """Get Tencent Cloud credentials from environment variables."""
    secret_id = os.environ.get('TENCENTCLOUD_SECRET_ID')
    secret_key = os.environ.get('TENCENTCLOUD_SECRET_KEY')

    if not secret_id or not secret_key:
        print("Error: TENCENTCLOUD_SECRET_ID and TENCENTCLOUD_SECRET_KEY must be set")
        print("Set them with:")
        print("  export TENCENTCLOUD_SECRET_ID='your-secret-id'")
        print("  export TENCENTCLOUD_SECRET_KEY='your-secret-key'")
        sys.exit(1)

    return credential.Credential(secret_id, secret_key)


def get_strategies(region=None, group_id=None, level=None):
    """
    Fetch inspection strategies from Tencent Cloud Smart Advisor.

    Args:
        region (str): Tencent Cloud region (e.g., ap-guangzhou)
        group_id (int): Filter by group ID
        level (int): Filter by risk level (1: High, 2: Medium, 3: Low, 4: Info)

    Returns:
        list: List of strategy objects
    """
    # Get default region from env or use default
    if not region:
        region = os.environ.get('TENCENTCLOUD_REGION', 'ap-guangzhou')

    # Initialize client
    cred = get_credentials()
    httpProfile = HttpProfile()
    httpProfile.endpoint = "advisor.tencentcloudapi.com"

    clientProfile = ClientProfile()
    clientProfile.httpProfile = httpProfile

    client = advisor_client.AdvisorClient(cred, region, clientProfile)

    # Create request
    req = models.DescribeStrategiesRequest()

    # Apply filters
    if group_id is not None:
        req.GroupIds = [group_id]
    if level is not None:
        req.Level = level

    try:
        resp = client.DescribeStrategies(req)
        strategies = []

        # Parse response
        if hasattr(resp, 'Strategies') and resp.Strategies:
            for item in resp.Strategies:
                strategy = {
                    'strategyId': getattr(item, 'StrategyId', ''),
                    'name': getattr(item, 'Name', ''),
                    'desc': getattr(item, 'Desc', ''),
                    'product': getattr(item, 'Service', 'Unknown'),
                    'productDesc': getattr(item, 'ProductDesc', ''),
                    'groupId': getattr(item, 'GroupId', ''),
                    'groupName': getattr(item, 'GroupName', ''),
                    'conditions': [],
                }

                # Parse conditions
                if hasattr(item, 'Conditions') and item.Conditions:
                    for condition in item.Conditions:
                        strategy['conditions'].append({
                            'conditionId': getattr(condition, 'ConditionId', ''),
                            'level': getattr(condition, 'Level', ''),
                            'levelDesc': getattr(condition, 'LevelDesc', ''),
                            'desc': getattr(condition, 'Desc', ''),
                        })

                # Apply level filter
                if level is not None:
                    has_level = any(
                        cond['level'] == level
                        for cond in strategy['conditions']
                    )
                    if not has_level:
                        continue

                strategies.append(strategy)

        return strategies

    except Exception as e:
        print(f"Error fetching strategies: {e}")
        return []


def print_strategies_table(strategies):
    """Print strategies as a Markdown table."""
    if not strategies:
        print("No strategies found.")
        return

    # Sort by group and name
    strategies.sort(key=lambda x: (x['groupId'], x['name']))

    print("\n| Strategy ID | Product | Group | Name | Description |")
    print("|-------------|---------|-------|------|-------------|")

    for strategy in strategies:
        strategy_id = strategy['strategyId']
        product = strategy['product']
        group_name = strategy['groupName']
        name = strategy['name']
        desc = strategy['desc'][:50] + '...' if len(strategy['desc']) > 50 else strategy['desc']

        print(f"| {strategy_id} | {product} | {group_name} | {name} | {desc} |")


def print_summary(strategies):
    """Print strategies summary."""
    group_counts = {}
    level_counts = {1: 0, 2: 0, 3: 0, 4: 0}
    level_desc = {1: 'High', 2: 'Medium', 3: 'Low', 4: 'Info'}

    for strategy in strategies:
        group = strategy['groupName']
        group_counts[group] = group_counts.get(group, 0) + 1

        for condition in strategy['conditions']:
            level = condition['level']
            level_counts[level] = level_counts.get(level, 0) + 1

    print(f"\n{'='*60}")
    print(f"Strategies Summary - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    print(f"Total Strategies: {len(strategies)}")

    # Count by level
    print(f"\nBy Risk Level:")
    for level, level_name in level_desc.items():
        count = level_counts[level]
        print(f"  {level_name} ({level}): {count}")

    # Count by group
    print(f"\nBy Group:")
    for group, count in sorted(group_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  {group}: {count}")

    print(f"{'='*60}\n")


def main():
    parser = argparse.ArgumentParser(description='Get Tencent Cloud Smart Advisor inspection strategies')
    parser.add_argument('--region', help='Tencent Cloud region (e.g., ap-guangzhou)')
    parser.add_argument('--group-id', help='Filter by group ID')
    parser.add_argument('--level', type=int, help='Filter by risk level (1: High, 2: Medium, 3: Low, 4: Info)')
    parser.add_argument('--json', action='store_true', help='Output as JSON instead of table')
    parser.add_argument('--output', '-o', help='Write output to file')

    args = parser.parse_args()

    # Fetch strategies
    strategies = get_strategies(args.region, args.group_id, args.level)

    # Print summary
    print_summary(strategies)

    # Output results
    if args.json:
        output = json.dumps(strategies, indent=2, ensure_ascii=False)
    else:
        print_strategies_table(strategies)
        output = json.dumps(strategies, indent=2, ensure_ascii=False)  # Keep for file output

    # Write to file if specified
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output)
        print(f"\nOutput written to {args.output}")


if __name__ == '__main__':
    main()

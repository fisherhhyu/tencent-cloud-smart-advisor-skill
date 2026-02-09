#!/usr/bin/env python3
"""
Get complete inspection results from Tencent Cloud Smart Advisor.
Includes strategies (rules) and risk instances.

Usage:
    python3 get_full_inspection.py [--region REGION] [--strategy-id STRATEGY_ID] [--level LEVEL] [--product PRODUCT]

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
    Fetch inspection strategies (rules) from Tencent Cloud Smart Advisor.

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
                    'repair': getattr(item, 'Repair', ''),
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


def get_risk_instances(region=None, strategy_id=None, product=None, healthy_only=False, level_filter=None):
    """
    Fetch risk instances from Tencent Cloud Smart Advisor.

    Args:
        region (str): Tencent Cloud region (e.g., ap-guangzhou)
        strategy_id (int): Filter by strategy ID
        product (str): Filter by product name
        healthy_only (bool): If True, show "Healthy" when no risks found
        level_filter (int): Filter by risk level (1-4)

    Returns:
        list: List of risk instance objects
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
    req = models.DescribeTaskStrategyRisksRequest()

    # Apply filters
    if strategy_id is not None:
        req.StrategyId = strategy_id
    else:
        req.StrategyId = 1  # Default strategy

    # Set limit
    req.Limit = 200  # Maximum
    req.Offset = 0

    try:
        resp = client.DescribeTaskStrategyRisks(req)
        risks = []

        # Parse response
        if hasattr(resp, 'Risks') and resp.Risks:
            for item in resp.Risks:
                risk = {
                    'riskId': getattr(item, 'RiskId', ''),
                    'appId': getattr(item, 'AppId', ''),
                    'level': getattr(item, 'Level', ''),
                    'levelDesc': getattr(item, 'LevelDesc', ''),
                    'riskDays': getattr(item, 'RiskDays', ''),
                    'conditionId': getattr(item, 'ConditionId', ''),
                    'resourceId': getattr(item, 'ResourceId', ''),
                    'riskType': getattr(item, 'RiskType', ''),
                    'suggestion': getattr(item, 'Advice', ''),
                    'status': getattr(item, 'Status', ''),
                    'region': getattr(item, 'Region', ''),
                }

                # Apply filters
                # Default filter: only include High and Medium risks
                if level_filter is None and not product and not healthy_only:
                    if risk['level'] not in ['1', '2']:  # 1: High, 2: Medium
                        continue
                # User-specified level filter
                if level_filter is not None:
                    if risk['level'] != str(level_filter):
                        continue
                # Product filter
                if product and risk['riskType'].lower() != product.lower():
                    continue

                risks.append(risk)

        # If healthy_only is True and no risks found, return "Healthy" status
        if healthy_only and not risks:
            return [{
                'riskId': 'healthy',
                'level': 'Healthy',
                'levelDesc': 'Healthy',
                'product': 'All',
                'resourceId': 'Healthy',
                'riskType': 'No Issues',
                'suggestion': 'All resources are healthy',
                'status': 'Healthy',
                'lastUpdateTime': datetime.now().isoformat(),
            }]

        return risks

    except Exception as e:
        print(f"Error fetching risk instances: {e}")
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


def print_risks_table(risks):
    """Print risks as a Markdown table."""
    if not risks:
        print("No risks found.")
        return

    # Sort by level priority
    level_priority = {'1': 0, '2': 1, '3': 2, '4': 3}  # 1: High, 2: Medium, 3: Low, 4: Info
    risks.sort(key=lambda x: level_priority.get(x['level'], 99))

    print("\n| Level | Level Desc | Risk Type | Resource | Suggestion |")
    print("|-------|-----------|-----------|----------|------------|")

    for risk in risks:
        level = risk['level']
        level_desc = risk['levelDesc']
        risk_type = risk['riskType']
        resource = risk['resourceId'][:30] + '...' if len(risk['resourceId']) > 30 else risk['resourceId']
        suggestion = risk['suggestion'][:40] + '...' if len(risk['suggestion']) > 40 else risk['suggestion']

        print(f"| {level} | {level_desc} | {risk_type} | {resource} | {suggestion} |")


def print_risks_summary(risks):
    """Print risks summary."""
    level_counts = {'1': 0, '2': 0, '3': 0, '4': 0}  # 1: High, 2: Medium, 3: Low, 4: Info
    level_desc = {'1': 'High', '2': 'Medium', '3': 'Low', '4': 'Info'}

    for risk in risks:
        level = risk['level']
        level_counts[level] = level_counts.get(level, 0) + 1

    print(f"\n{'='*60}")
    print(f"Risk Summary - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    print(f"Total Risks: {len(risks)}")

    if level_counts['1'] > 0:
        print(f"  High:     {level_counts['1']}")
    if level_counts['2'] > 0:
        print(f"  Medium:   {level_counts['2']}")
    if level_counts['3'] > 0:
        print(f"  Low:      {level_counts['3']}")
    if level_counts['4'] > 0:
        print(f"  Info:     {level_counts['4']}")

    print(f"{'='*60}\n")


def main():
    parser = argparse.ArgumentParser(description='Get complete inspection results from Tencent Cloud Smart Advisor')
    parser.add_argument('--region', help='Tencent Cloud region (e.g., ap-guangzhou)')
    parser.add_argument('--strategy-id', type=int, help='Filter by strategy ID')
    parser.add_argument('--level', type=int, help='Filter by risk level (1: High, 2: Medium, 3: Low, 4: Info)')
    parser.add_argument('--product', help='Filter by product name')
    parser.add_argument('--json', action='store_true', help='Output as JSON instead of table')
    parser.add_argument('--output', '-o', help='Write output to file')
    parser.add_argument('--show-strategies', action='store_true', help='Show inspection strategies (rules)')
    parser.add_argument('--healthy-only', action='store_true', help='Show "Healthy" when no High/Medium risks found')

    args = parser.parse_args()

    # Fetch strategies
    if args.show_strategies:
        strategies = get_strategies(args.region)
        print("\n" + "="*60)
        print("  Inspection Strategies (Rules)")
        print("="*60 + "\n")

        print_strategies_table(strategies)

        strategies_json = json.dumps(strategies, indent=2, ensure_ascii=False)

        if args.json:
            output = strategies_json
        else:
            output = strategies_json  # Keep for file output
    else:
        # Fetch risk instances
        risks = get_risk_instances(args.region, args.strategy_id, args.product, args.healthy_only, args.level)

        # Print summary
        print_risks_summary(risks)

        # Output results
        if args.json:
            output = json.dumps(risks, indent=2, ensure_ascii=False)
        else:
            print_risks_table(risks)
            output = json.dumps(risks, indent=2, ensure_ascii=False)  # Keep for file output

    # Write to file if specified
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output)
        print(f"\nOutput written to {args.output}")


if __name__ == '__main__':
    main()

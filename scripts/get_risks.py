#!/usr/bin/env python3
"""
Get risk inspection results from Tencent Cloud Advisor.

Usage:
    python3 get_risks.py [--region REGION] [--level LEVEL] [--product PRODUCT]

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


def get_risks(region=None, risk_level=None, product=None, healthy_only=False):
    """
    Fetch risk inspection results from Tencent Cloud Advisor.

    Args:
        region (str): Tencent Cloud region (e.g., ap-guangzhou)
        risk_level (str): Filter by risk level (Critical, High, Medium, Low, Info)
        product (str): Filter by product name
        healthy_only (bool): If True, show "Healthy" when no risks found

    Returns:
        list: List of risk objects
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
    req = models.DescribeRiskCheckTaskReportRequest()

    try:
        resp = client.DescribeRiskCheckTaskReport(req)
        risks = []

        # Parse response
        if hasattr(resp, 'RiskList') and resp.RiskList:
            for item in resp.RiskList:
                risk = {
                    'riskId': getattr(item, 'RiskId', ''),
                    'level': getattr(item, 'RiskLevel', 'Info'),
                    'product': getattr(item, 'Service', 'Unknown'),
                    'resourceType': getattr(item, 'ResourceType', ''),
                    'resourceId': getattr(item, 'ResourceId', ''),
                    'riskType': getattr(item, 'RiskType', ''),
                    'suggestion': getattr(item, 'Advice', ''),
                    'status': getattr(item, 'Status', 'Pending'),
                    'lastUpdateTime': getattr(item, 'LastUpdateTime', ''),
                }

                # Apply filters
                # Default filter: only include High and Medium risks
                if not risk_level and not product and not healthy_only:
                    if risk['level'] not in ['High', 'Medium']:
                        continue
                # User-specified filters
                if risk_level and risk['level'] != risk_level:
                    continue
                if product and risk['product'] != product:
                    continue

                risks.append(risk)

        # If healthy_only is True and no risks found, return "Healthy" status
        if healthy_only and not risks:
            return [{
                'riskId': 'healthy',
                'level': 'Healthy',
                'product': 'All',
                'resourceType': 'System',
                'resourceId': 'Healthy',
                'riskType': 'No Issues',
                'suggestion': 'All resources are healthy',
                'status': 'Healthy',
                'lastUpdateTime': datetime.now().isoformat(),
            }]

        return risks

    except Exception as e:
        print(f"Error fetching risks: {e}")
        return []


def print_risks_table(risks):
    """Print risks as a Markdown table."""
    if not risks:
        print("No risks found.")
        return

    # Sort by level priority
    level_priority = {'Critical': 0, 'High': 1, 'Medium': 2, 'Low': 3, 'Info': 4}
    risks.sort(key=lambda x: level_priority.get(x['level'], 99))

    print("\n| Level | Product | Risk Type | Resource | Suggestion |")
    print("|-------|---------|-----------|----------|------------|")

    for risk in risks:
        level = risk['level']
        product = risk['product']
        risk_type = risk['riskType']
        resource = risk['resourceId'][:30] + '...' if len(risk['resourceId']) > 30 else risk['resourceId']
        suggestion = risk['suggestion'][:40] + '...' if len(risk['suggestion']) > 40 else risk['suggestion']

        print(f"| {level} | {product} | {risk_type} | {resource} | {suggestion} |")


def print_summary(risks):
    """Print risk summary."""
    level_counts = {'Critical': 0, 'High': 0, 'Medium': 0, 'Low': 0, 'Info': 0}

    for risk in risks:
        level = risk['level']
        level_counts[level] = level_counts.get(level, 0) + 1

    print(f"\n{'='*60}")
    print(f"Risk Summary - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    print(f"Total Risks: {len(risks)}")
    print(f"  Critical: {level_counts['Critical']}")
    print(f"  High:     {level_counts['High']}")
    print(f"  Medium:   {level_counts['Medium']}")
    print(f"  Low:      {level_counts['Low']}")
    print(f"  Info:     {level_counts['Info']}")
    print(f"{'='*60}\n")


def main():
    parser = argparse.ArgumentParser(description='Get Tencent Cloud Advisor risk inspection results')
    parser.add_argument('--region', help='Tencent Cloud region (e.g., ap-guangzhou)')
    parser.add_argument('--level', help='Filter by risk level (Critical, High, Medium, Low, Info)')
    parser.add_argument('--product', help='Filter by product name')
    parser.add_argument('--json', action='store_true', help='Output as JSON instead of table')
    parser.add_argument('--output', '-o', help='Write output to file')
    parser.add_argument('--healthy-only', action='store_true', help='Show "Healthy" when no risks found (for High/Medium only)')

    args = parser.parse_args()

    # Fetch risks (only High and Medium by default, or if healthy_only is True)
    risks = get_risks(args.region, args.level, args.product, args.healthy_only)

    # Print summary
    print_summary(risks)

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

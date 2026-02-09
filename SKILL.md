---
name: tencent-cloud-smart-advisor
description: Tencent Cloud Smart Advisor integration for risk inspection, analysis, and automated remediation via tccli. Use when the user needs to check Tencent Cloud product resources for inspection risks or issues, analyze infrastructure security and configuration risks, get risk lists (High/Medium priority by default, showing "Healthy" status when no issues found), fix configuration risks using tccli with user confirmation, generate risk reports in Markdown table format, or query the health status of Tencent Cloud infrastructure. This skill is optimized for High and Medium priority risks.
---

# Tencent Cloud Smart Advisor

## Overview

This skill enables OpenClaw to inspect Tencent Cloud infrastructure risks via the Smart Advisor service and remediate configuration issues using tccli. All remediation actions require explicit user confirmation before execution.

## Prerequisites

### 1. Tencent Cloud Credentials

Users must configure Tencent Cloud Access Key (AK) and Secret Key (SK) securely. Store credentials in environment variables or a secure configuration file:

```bash
# Recommended: Environment variables
export TENCENTCLOUD_SECRET_ID="your-secret-id"
export TENCENTCLOUD_SECRET_KEY="your-secret-key"
export TENCENTCLOUD_REGION="ap-guangzhou"  # or other region
```

⚠️ **Security Warning**: Never hardcode credentials in scripts or SKILL.md. Always use environment variables or secure credential management.

### 2. Install Dependencies

Install tccli (Tencent Cloud CLI):

```bash
# Using pip
pip3 install tccli

# Verify installation
tccli version
```

After installation, configure tccli:

```bash
# Configure
tccli configure set secretId $TENCENTCLOUD_SECRET_ID
tccli configure set secretKey $TENCENTCLOUD_SECRET_KEY
tccli configure set region $TENCENTCLOUD_REGION
```

## Workflow

### Step 1: Get Risk List

Use `scripts/get_risks.py` to fetch the risk inspection results from Tencent Cloud Smart Advisor.

**Default Behavior:**
- Only shows **High** and **Medium** priority risks
- Shows **"Healthy"** status when no risks found
- Critical and Low risks are filtered out by default

**Usage:**
```bash
python3 scripts/get_risks.py [--region REGION] [--level LEVEL] [--product PRODUCT] [--healthy-only]
```

**Examples:**
```bash
# Get High and Medium risks (default)
python3 scripts/get_risks.py

# Get all High risks only
python3 scripts/get_risks.py --level High

# Get CVM product risks
python3 scripts/get_risks.py --product CVM

# Show "Healthy" status even if no High/Medium risks found
python3 scripts/get_risks.py --healthy-only
```

### Step 2: Analyze and Prioritize Risks

When presenting risks to the user:

1. **Group by risk level** - Show High risks first, then Medium risks
2. **Show "Healthy" status** - If no High/Medium risks found, display "Healthy" status for all products
3. **Clarify priority** with the user:
   - "I found 5 High risks and 12 Medium risks. Which ones do you want me to address?"
   - "Should I focus on specific products or all risks?"

### Step 3: Confirm Remediation Plan

Before any remediation action:

1. **Explain the fix** - Describe what the tccli command will do
2. **Show the command** - Display the exact tccli command to be executed
3. **Get explicit confirmation** - Ask: "Do you want me to execute this command? (yes/no)"

**Never execute any remediation command without user confirmation.**

Example interaction:
```
User: Check my Tencent Cloud advisor risks
Codex: [Running get_risks.py]
Found 5 High risks and 12 Medium risks.
Status: 2 products are Healthy, 3 products have issues.

| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| High | CVM | Security Group | ins-xxx | Remove port 22 from public access |
| Medium | CLB | Configuration | lb-xxx | Enable HTTP/3 |

User: Fix the security group risk
Codex: To fix this risk, I will run:
  tccli cfw ModifySecurityGroupRule --RuleId sg-rule-xxx --Action accept

This will modify the security group rule to allow the specified traffic.
Do you want me to execute this command? (yes/no)

User: yes
Codex: [Executes command and reports result]
✅ Successfully fixed risk risk-001. Security group rule modified.

User: Generate a report
Codex: [Generates report in Markdown format]
[Shows complete remediation report]
```

### Step 4: Execute Remediation

Use `scripts/fix_risk.py` to execute a tccli command to fix a specific risk.

**Usage:**
```bash
python3 scripts/fix_risk.py --risk-id <risk-id> --command "<tccli-command>"
```

**Parameters:**
- `--risk-id`: The risk ID being fixed (for logging)
- `--command`: The tccli command to execute

**Output:** Result of the command execution

### Step 5: Generate Report

After remediation, generate a Markdown table report:

```markdown
## Risk Remediation Report

**Date:** 2026-02-06
**Region:** ap-guangzhou

### Summary
- Total Products: 10
- Healthy: 7
- High Risks: 2
- Medium Risks: 1
- Fixed: 1
- Pending: 2

### Remediation Details

| Risk ID | Level | Product | Status | Command |
|---------|-------|---------|--------|---------|
| risk-001 | High | CVM | ✅ Fixed | tccli cvm ModifyInstances... |
| risk-002 | Medium | CLB | ❌ Failed | tccli clb... |
```

## Risk Types and Common Fixes

See [references/risk_fixes.md](references/risk_fixes.md) for detailed mapping of risk types to remediation commands.

Common categories:

### Security Risks
- Security Group: Open ports, unauthorized access
- SSL/TLS: Expired certificates, weak encryption
- IAM: Over-privileged roles, unused access keys

### Configuration Risks
- CVM: Outdated instances, improper resource allocation
- CLB: Backend health checks, protocol settings
- COS: Bucket policies, lifecycle rules

### Operational Risks
- Monitoring: Missing alarms, improper thresholds
- Backup: No backups enabled, retention period too short
- Cost: Unoptimized resource usage, idle resources

## Safety Guidelines

### ⚠️ Critical Rules

1. **User confirmation is mandatory** - Never execute without explicit yes/no confirmation
2. **Read-only operations are safe** - You can query and analyze freely without confirmation
3. **Write operations require approval** - Any tccli command that modifies resources must be confirmed
4. **Test in non-production first** - Advise users to test in a test environment if available
5. **Keep audit trail** - Log all executed commands for review

### When to Decline

If the user requests automatic or unconfirmed remediation, respond:

"I cannot execute remediation commands without your explicit confirmation. Please review the proposed fixes and confirm each action."

### Resource Conflicts

If multiple users or processes might modify the same resource:
1. Check for potential conflicts before executing
2. Warn the user: "This resource might be modified by other processes. Are you sure?"
3. Suggest using a maintenance window or coordinating with other teams

## Default Behavior

### Risk Filtering

By default, this skill:
- **Shows only High and Medium priority risks**
- **Filters out Critical and Low risks**
- **Shows "Healthy" status** when no High/Medium risks found for a product

**Rationale:** This focuses on actionable risks that need attention while avoiding overwhelming the user with too many items.

### Health Status

When queried for risks, the skill will:
1. Show all products
2. For products with High/Medium risks: Display the risks
3. For products without High/Medium risks: Display "Healthy" status

Example output:
```markdown
## Risk Status

**Total Products Checked:** 10

### Products with Issues (High/Medium)
| Level | Product | Risk Type | Resource |
|-------|---------|-----------|----------|
| High | CVM | Security Group | ins-xxx |
| Medium | CLB | SSL Certificate | lb-xxx |

### Healthy Products
| Product | Status |
|---------|--------|
| COS | ✅ Healthy |
| VPC | ✅ Healthy |
| MySQL | ✅ Healthy |
```

## Troubleshooting

### tccli Not Found
```
Error: tccli command not found
```
Solution: Install tccli using `pip3 install tccli` and configure credentials.

### Authentication Failed
```
Error: AuthFailure
```
Solution: Verify TENCENTCLOUD_SECRET_ID and TENCENTCLOUD_SECRET_KEY are correct.

### Region Not Specified
```
Error: MissingRegion
```
Solution: Set TENCENTCLOUD_REGION environment variable or use `--region` flag.

### Permission Denied
```
Error: UnauthorizedOperation
```
Solution: Ensure the AK/SK has the necessary permissions for the requested operations.

## Scripts

### get_risks.py

Fetches the risk inspection results from Tencent Cloud Smart Advisor.

**Usage:**
```bash
python3 scripts/get_risks.py [--region REGION] [--level LEVEL] [--product PRODUCT] [--healthy-only]
```

**Output:** JSON array of risk objects or "Healthy" status, with fields:
- riskId: Unique risk identifier
- level: High/Medium/Healthy (filtered by default)
- product: Product name (CVM, CLB, etc.)
- resourceType: Type of resource affected
- resourceId: Resource identifier
- riskType: Type of risk
- suggestion: Remediation suggestion
- status: Current status
- lastUpdateTime: Last update timestamp

**Default Behavior:** Only shows High and Medium priority risks. Shows "Healthy" status when no High/Medium risks found.

### fix_risk.py

Executes a tccli command to fix a specific risk.

**Usage:**
```bash
python3 scripts/fix_risk.py --risk-id <risk-id> --command "<tccli-command>"
```

**Parameters:**
- `--risk-id`: The risk ID being fixed (for logging)
- `--command`: The tccli command to execute

**Output:** Result of the command execution

## References

- [references/risk_fixes.md](references/risk_fixes.md) - Detailed mapping of risk types to remediation commands
- [references/advisor_api.md](references/advisor_api.md) - Tencent Cloud Smart Advisor API reference
- [references/tccli_guide.md](references/tccli_guide.md) - tccli command reference and usage patterns

## Example Session

```
User: Check my Tencent Cloud advisor risks
Codex: [Running get_risks.py]
Checked 10 products.
Status: 7 Healthy, 2 products have issues.

Found 3 High risks and 5 Medium risks.
Which risk levels do you want me to address?

User: High
Codex: Here are the High risks:

| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| High | CVM | Security Group | ins-abc123 | Remove port 22 from public access |
| High | CLB | SSL Certificate | lb-def456 | Update expired certificate |
| High | VPC | Configuration | vpc-xyz789 | Enable flow logs |

User: Fix the first one
Codex: To fix the security group risk, I will run:

tccli cfw ModifySecurityGroupRule --RuleId sg-rule-xxx --Action accept --Protocol TCP --Port 22 --CidrBlock YOUR.SPECIFIC.IP/32

This will remove public access to port 22 for instance ins-abc123.
Do you want me to execute this command? (yes/no)

User: yes
Codex: [Executing fix_risk.py]
✅ Successfully fixed risk risk-001. Security group rule modified.

User: Check COS
Codex: [Running get_risks.py --product COS]
COS is ✅ Healthy.

User: Generate a report
Codex: [Generating report in Markdown format...]
[Shows complete remediation report]
```

## Best Practices

1. **Prioritize High and Medium risks** - These are the actionable risks that need attention
2. **Document all actions** - Keep a clear log of what was changed
3. **Verify changes** - After fixing, confirm the risk is resolved
4. **Communicate clearly** - Explain what each command does in plain language
5. **Be conservative** - When uncertain, ask rather than guess

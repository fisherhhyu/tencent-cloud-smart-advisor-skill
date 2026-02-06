---
name: tencent-cloud-advisor
description: Tencent Cloud Advisor integration for risk inspection and automated remediation via tccli. Use when the user needs to get risk inspection results, analyze risk priorities and types, fix configuration risks using tccli with user confirmation, or generate risk reports in Markdown table format.
---

# Tencent Cloud Advisor

## Overview

This skill enables OpenClaw to inspect Tencent Cloud infrastructure risks via the Advisor service and remediate configuration issues using tccli. All remediation actions require explicit user confirmation before execution.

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

### 2. Install tccli

tccli is the Tencent Cloud command-line interface. Install it before using this skill:

```bash
# Using pip
pip3 install tccli

# Verify installation
tccli version
```

After installation, configure tccli:

```bash
tccli configure set secretId $TENCENTCLOUD_SECRET_ID
tccli configure set secretKey $TENCENTCLOUD_SECRET_KEY
tccli configure set region $TENCENTCLOUD_REGION
```

## Workflow

### Step 1: Get Risk List

Use `scripts/get_risks.py` to fetch the risk inspection results:

```bash
python3 scripts/get_risks.py
```

This retrieves all risks from Tencent Cloud Advisor and returns them in a structured format.

**Risk Levels** (as defined by Tencent Cloud Advisor):
- **Critical** (严重) - Highest priority, immediate action required
- **High** (高危) - High priority, should be addressed soon
- **Medium** (中危) - Medium priority, schedule for remediation
- **Low** (低危) - Low priority, can be addressed later
- **Info** (提示) - Informational, no immediate action needed

### Step 2: Analyze and Prioritize Risks

When presenting risks to the user:

1. **Group by risk level** - Show Critical and High risks first
2. **Clarify priority** with the user:
   - "I found 5 Critical risks, 12 High risks, and 8 Medium risks. Which risk levels do you want me to address?"
   - "Should I focus on specific products or all risks?"
3. **Display as Markdown table** with columns:
   - Risk Level
   - Product
   - Risk Type
   - Resource ID
   - Suggestion

Example table format:

```markdown
| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| Critical | CVM | Security Group | ins-xxx | Remove port 22 from public access |
| High | CLB | Configuration | lb-xxx | Enable HTTP/3 |
```

### Step 3: Confirm Remediation Plan

Before any remediation action:

1. **Explain the fix** - Describe what the tccli command will do
2. **Show the command** - Display the exact tccli command to be executed
3. **Get explicit confirmation** - Ask: "Do you want me to execute this command? (yes/no)"

**Never execute any remediation command without user confirmation.**

Example interaction:
```
User: Fix the security group risk
Codex: To fix this risk, I will run:
  tccli cfw ModifySecurityGroupRule --RuleId xxx --Action accept

This will modify the security group rule to allow the specified traffic.
Do you want me to execute this command? (yes/no)
User: yes
Codex: [Executes command and reports result]
```

### Step 4: Execute Remediation

Use `scripts/fix_risk.py` to execute the remediation:

```bash
python3 scripts/fix_risk.py --risk-id <risk-id> --command <tccli-command>
```

The script will:
1. Validate the command
2. Execute via tccli
3. Capture and return the result
4. Log the action

### Step 5: Generate Report

After remediation, generate a Markdown table report:

```markdown
## Risk Remediation Report

**Date:** 2026-02-06
**Region:** ap-guangzhou

### Summary
- Total Risks: 25
- Fixed: 8
- Pending: 17
- Manual Review Required: 3

### Remediation Details

| Risk ID | Level | Product | Status | Command |
|---------|-------|---------|--------|---------|
| risk-001 | Critical | CVM | ✅ Fixed | tccli cvm ModifyInstances... |
| risk-002 | High | CLB | ❌ Failed | tccli clb... |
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

Fetches the risk inspection results from Tencent Cloud Advisor.

**Usage:**
```bash
python3 scripts/get_risks.py [--region <region>] [--level <risk-level>]
```

**Output:** JSON array of risk objects with fields:
- riskId: Unique risk identifier
- level: Critical/High/Medium/Low/Info
- product: Product name (CVM, CLB, etc.)
- resourceType: Type of resource affected
- resourceId: Resource identifier
- riskType: Type of risk
- suggestion: Remediation suggestion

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
- [references/advisor_api.md](references/advisor_api.md) - Tencent Cloud Advisor API reference
- [references/tccli_guide.md](references/tccli_guide.md) - tccli command reference and usage patterns

## Example Session

```
User: Check my Tencent Cloud advisor risks
Codex: [Running get_risks.py]
Found 25 risks:
- 5 Critical
- 12 High
- 8 Medium

Which risk levels do you want me to address?

User: Critical and High
Codex: Here are the Critical and High risks:

| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| Critical | CVM | Security Group | ins-abc123 | Remove port 22 from public access |
| Critical | CLB | SSL Certificate | lb-def456 | Update expired certificate |
| ...

User: Fix the first one
Codex: To fix the security group risk, I will run:

tccli cfw ModifySecurityGroupRule --RuleId sg-rule-xxx --Action drop --Protocol TCP --Port 22

This will remove public access to port 22 for instance ins-abc123.
Do you want me to execute this command? (yes/no)

User: yes
Codex: [Executing fix_risk.py]
✅ Successfully fixed risk risk-001. Security group rule modified.

User: Generate a report
Codex: [Generating report in Markdown format...]
[Shows complete remediation report]
```

## Best Practices

1. **Prioritize Critical risks** - Always address Critical and High risks first
2. **Document all actions** - Keep a clear log of what was changed
3. **Verify changes** - After fixing, confirm the risk is resolved
4. **Communicate clearly** - Explain what each command does in plain language
5. **Be conservative** - When uncertain, ask rather than guess

# Risk Fix Reference

This document provides detailed mapping of risk types to remediation commands and strategies for Tencent Cloud Advisor.

## Table of Contents

- [Security Risks](#security-risks)
  - [Security Group Risks](#security-group-risks)
  - [SSL/TLS Risks](#ssltls-risks)
  - [IAM Risks](#iam-risks)
- [Configuration Risks](#configuration-risks)
  - [CVM Risks](#cvm-risks)
  - [CLB Risks](#clb-risks)
  - [COS Risks](#cos-risks)
- [Operational Risks](#operational-risks)
  - [Monitoring Risks](#monitoring-risks)
  - [Backup Risks](#backup-risks)
  - [Cost Risks](#cost-risks)

---

## Security Risks

### Security Group Risks

#### Open Port 22 (SSH) from Public Internet
**Risk Level:** Critical

**Problem:** Security group allows SSH access (port 22) from any IP address (0.0.0.0/0).

**Remediation:**
```bash
# Revoke the open rule
tccli cfw ModifySecurityGroupRule \
  --RuleId sg-rule-xxx \
  --Action drop \
  --Protocol TCP \
  --Port 22 \
  --CidrBlock 0.0.0.0/0

# Add a restrictive rule (allow from specific IP only)
tccli cfw CreateSecurityGroupRule \
  --SecurityGroupId sg-xxxxx \
  --Action accept \
  --Protocol TCP \
  --Port 22 \
  --CidrBlock YOUR.SPECIFIC.IP/32
```

**Manual Steps Required:**
1. Identify the IP addresses that need SSH access
2. Update security group rules to restrict access
3. Remove the 0.0.0.0/0 rule

---

#### Open Port 3389 (RDP) from Public Internet
**Risk Level:** Critical

**Problem:** Security group allows RDP access (port 3389) from any IP address (0.0.0.0/0).

**Remediation:**
```bash
# Similar to port 22, but use port 3389
tccli cfw ModifySecurityGroupRule \
  --RuleId sg-rule-xxx \
  --Action drop \
  --Protocol TCP \
  --Port 3389 \
  --CidrBlock 0.0.0.0/0
```

**Manual Steps Required:** Same as port 22.

---

#### Security Group Allows All Traffic
**Risk Level:** Critical

**Problem:** Security group has a rule allowing all protocols and ports from any source.

**Remediation:**
```bash
# Revoke the allow-all rule
tccli cfw DeleteSecurityGroupRule \
  --SecurityGroupId sg-xxxxx \
  --RuleId sg-rule-xxx

# Implement least-privilege rules
# Add specific rules for required traffic only
tccli cfw CreateSecurityGroupRule \
  --SecurityGroupId sg-xxxxx \
  --Action accept \
  --Protocol TCP \
  --Port 80 \
  --CidrBlock 0.0.0.0/0  # HTTP access (if needed)
```

**Manual Steps Required:**
1. Document all required traffic patterns
2. Create specific rules for each pattern
3. Remove overly permissive rules

---

### SSL/TLS Risks

#### Expired SSL Certificate
**Risk Level:** Critical

**Problem:** SSL certificate has expired, causing HTTPS connections to fail.

**Remediation:**
```bash
# For CLB
tccli clb ReplaceCert \
  --LoadBalancerId lb-xxxxx \
  --CertId new-cert-xxx \
  --ListenerId listener-xxx

# For API Gateway
tccli apigateway ModifyService \
  --ServiceId svc-xxxxx \
  --CertId new-cert-xxx
```

**Manual Steps Required:**
1. Renew or purchase a new SSL certificate
2. Upload the new certificate to SSL Certificate Service
3. Associate the new certificate with the resource

---

#### Weak SSL Configuration
**Risk Level:** High

**Problem:** SSL/TLS configuration uses weak ciphers or outdated protocols.

**Remediation:**
```bash
# For CLB - enable modern protocols only
tccli clb ModifyListener \
  --LoadBalancerId lb-xxxxx \
  --ListenerId listener-xxx \
  --Protocol HTTPS \
  --SslMode mutual \
  --SslCiphers "TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256:TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384"
```

**Manual Steps Required:** Review and update cipher suites according to security best practices.

---

### IAM Risks

#### Over-privileged IAM User
**Risk Level:** High

**Problem:** IAM user has more permissions than necessary for their role.

**Remediation:**
```bash
# List user policies
tccli cam ListUserPolicies \
  --SubUin user-xxx

# Detach overly permissive policies
tccli cam DetachUserPolicy \
  --PrincipalId user-xxx \
  --PolicyId policy-xxx

# Attach least-privilege policy
tccli cam AttachUserPolicy \
  --PrincipalId user-xxx \
  --PolicyId minimal-policy-xxx
```

**Manual Steps Required:**
1. Audit user activities to determine required permissions
2. Create custom policy with minimal required permissions
3. Test with reduced permissions

---

#### Unused Access Keys
**Risk Level:** Medium

**Problem:** IAM user has access keys that haven't been used recently.

**Remediation:**
```bash
# List access keys
tccli cam ListAccessKeys \
  --TargetUin user-xxx

# Delete unused key
tccli cam DeleteAccessKey \
  --AccessKeyId AKIDxxxxxxxxx \
  --SecretId xxxxxxx
```

**Manual Steps Required:** Verify with the user that the key is no longer needed before deletion.

---

## Configuration Risks

### CVM Risks

#### Outdated CVM Instance
**Risk Level:** Medium

**Problem:** CVM instance is running an outdated operating system version.

**Remediation:**
```bash
# Stop the instance first
tccli cvm StopInstances \
  --InstanceIds.0 ins-xxxxx

# Upgrade the OS (this is a manual process via console or SSH)
# No direct tccli command for OS upgrade
```

**Manual Steps Required:**
1. Create a snapshot before upgrading
2. SSH into the instance and upgrade the OS
3. Reboot and verify functionality

---

#### Insufficient Disk Space
**Risk Level:** High

**Problem:** CVM instance disk is running low on space.

**Remediation:**
```bash
# Expand the disk
tccli cvm ResizeDisk \
  --DiskId disk-xxxxx \
  --DiskSize 100  # New size in GB
```

**Manual Steps Required:**
1. Resize the disk
2. Extend the file system (depends on OS type)
3. Verify available space

---

### CLB Risks

#### Backend Health Check Failed
**Risk Level:** High

**Problem:** CLB backend CVM instances are failing health checks.

**Remediation:**
```bash
# Check health status
tccli clb DescribeTargetHealth \
  --LoadBalancerId lb-xxxxx

# Update health check configuration
tccli clm ModifyTargetHealth \
  --LoadBalancerId lb-xxxxx \
  --ListenerId listener-xxx \
  --HealthCheck {
    "TimeOut": 5,
    "IntervalTime": 10,
    "HealthNum": 3,
    "UnHealthNum": 3
  }
```

**Manual Steps Required:**
1. Investigate why backend instances are unhealthy
2. Fix application or network issues
3. Verify health checks pass

---

#### Missing HTTP/3 Support
**Risk Level:** Low

**Problem:** CLB doesn't have HTTP/3 enabled for improved performance.

**Remediation:**
```bash
tccli clb ModifyListener \
  --LoadBalancerId lb-xxxxx \
  --ListenerId listener-xxx \
  --Protocol HTTP \
  --EnableHttp3 true
```

---

### COS Risks

#### Public Bucket Access
**Risk Level:** High

**Problem:** COS bucket is publicly accessible, exposing data.

**Remediation:**
```bash
# Set bucket to private
tccli cos PutBucketACL \
  --Bucket mybucket-1234567890 \
  --ACL private

# Or update bucket policy
tccli cos PutBucketPolicy \
  --Bucket mybucket-1234567890 \
  --Policy "{\"Version\":\"2012-10-17\",\"Statement\":[]}"
```

**Manual Steps Required:**
1. Verify no public access is required
2. Review bucket access logs before making changes

---

#### Missing Bucket Lifecycle
**Risk Level:** Medium

**Problem:** COS bucket has no lifecycle policy, leading to accumulation of old data.

**Remediation:**
```bash
tccli cos PutBucketLifecycle \
  --Bucket mybucket-1234567890 \
  --LifecycleConfiguration {
    "Rules": [{
      "ID": "DeleteOldFiles",
      "Status": "Enabled",
      "Filter": {"Prefix": ""},
      "Expiration": {"Days": 90}
    }]
  }
```

---

## Operational Risks

### Monitoring Risks

#### Missing Alarm Policy
**Risk Level:** High

**Problem:** Critical metrics don't have alarm policies configured.

**Remediation:**
```bash
# Create alarm policy
tccli monitor CreateAlarmPolicy \
  --PolicyName "CVM CPU High" \
  --MonitorType MT_QCE \
  --Period 60 \
  --Conditions.0 {
    "MetricName": "CPUUsage",
    "Period": 60,
    "Operator": ">",
    "Value": 80,
    "Duration": 5
  }
```

---

### Backup Risks

#### No Backup Enabled
**Risk Level:** Critical

**Problem:** CVM instance doesn't have automatic backups configured.

**Remediation:**
```bash
tccli cvm AssociateInstancesAutoSnapshot \
  --InstanceIds.0 ins-xxxxx \
  --AutoSnapshotPolicyId asp-xxxxx
```

**Manual Steps Required:**
1. Create an appropriate snapshot policy if one doesn't exist
2. Associate it with the instance

---

### Cost Risks

#### Idle Resources
**Risk Level:** Medium

**Problem:** Resources are running but not being used.

**Remediation:**
```bash
# Stop idle CVM
tccli cvm StopInstances \
  --InstanceIds.0 ins-xxxxx

# Release idle CLB
tccli clb DeleteLoadBalancer \
  --LoadBalancerId lb-xxxxx
```

**Manual Steps Required:**
1. Verify resources are truly idle
2. Confirm no dependencies exist before deletion

---

## Important Notes

### Before Executing Any Fix

1. **Read the fix carefully** - Understand what it will do
2. **Verify resource IDs** - Ensure you're modifying the correct resource
3. **Test in non-production** - If possible, test in a test environment first
4. **Create backups** - Create snapshots or backups before making changes
5. **Get user confirmation** - Never execute without explicit approval

### Risk Level Priority

Execute fixes in this order:
1. **Critical** - Immediate action required
2. **High** - Address as soon as possible
3. **Medium** - Schedule for remediation
4. **Low** - Address when convenient
5. **Info** - Informational only

### Common Patterns

Most fixes follow this pattern:
1. **Query** - Get current state
2. **Modify** - Apply the fix
3. **Verify** - Confirm the fix worked
4. **Monitor** - Watch for regressions

### Error Handling

If a fix fails:
1. Read the error message carefully
2. Check resource IDs and parameters
3. Verify credentials and permissions
4. Try the command manually to understand the issue
5. Inform the user and suggest manual intervention if needed

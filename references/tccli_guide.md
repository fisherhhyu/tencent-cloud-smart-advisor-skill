# tccli Command Reference

This document provides a reference for using tccli (Tencent Cloud Command Line Interface) to manage Tencent Cloud resources.

## Installation

### Install via pip

```bash
pip3 install tccli
```

### Verify Installation

```bash
tccli version
```

Expected output:
```
3.0.x
```

## Configuration

### Configure Credentials

```bash
# Set Secret ID
tccli configure set secretId YOUR_SECRET_ID

# Set Secret Key
tccli configure set secretKey YOUR_SECRET_KEY

# Set default region
tccli configure set region ap-guangzhou
```

Or use environment variables (recommended for scripts):

```bash
export TENCENTCLOUD_SECRET_ID="your-secret-id"
export TENCENTCLOUD_SECRET_KEY="your-secret-key"
export TENCENTCLOUD_REGION="ap-guangzhou"
```

### View Configuration

```bash
tccli configure list
```

### Clear Configuration

```bash
tccli configure remove
```

## Command Syntax

### Basic Syntax

```bash
tccli [service] [action] [options]
```

### Common Options

| Option | Description | Example |
|--------|-------------|---------|
| `--region` | Target region | `--region ap-guangzhou` |
| `--version` | API version | `--version 2017-03-12` |
| `--output` | Output format (json, table) | `--output json` |
| `--filter` | Filter results | `--filter Name=instance-type,Values=S5.MEDIUM2` |
| `--secret-id` | Override Secret ID | `--secret-id AKIDxxxxx` |
| `--secret-key` | Override Secret Key | `--secret-key xxxxx` |

## Common Services

### CVM (Cloud Virtual Machine)

#### List Instances

```bash
tccli cvm DescribeInstances --region ap-guangzhou
```

#### Stop Instance

```bash
tccli cvm StopInstances \
  --region ap-guangzhou \
  --InstanceIds.0 ins-xxxxx
```

#### Start Instance

```bash
tccli cvm StartInstances \
  --region ap-guangzhou \
  --InstanceIds.0 ins-xxxxx
```

#### Reboot Instance

```bash
tccli cvm RebootInstances \
  --region ap-guangzhou \
  --InstanceIds.0 ins-xxxxx
```

#### Resize Disk

```bash
tccli cvm ResizeDisk \
  --region ap-guangzhou \
  --DiskId disk-xxxxx \
  --DiskSize 100
```

---

### CLB (Cloud Load Balancer)

#### Describe Load Balancers

```bash
tccli clb DescribeLoadBalancers --region ap-guangzhou
```

#### Modify Listener

```bash
tccli clb ModifyListener \
  --region ap-guangzhou \
  --LoadBalancerId lb-xxxxx \
  --ListenerId listener-xxx \
  --HealthCheck '{"TimeOut":5,"IntervalTime":10}'
```

#### Delete Load Balancer

```bash
tccli clb DeleteLoadBalancer \
  --region ap-guangzhou \
  --LoadBalancerId lb-xxxxx
```

---

### COS (Cloud Object Storage)

#### Put Bucket ACL

```bash
tccli cos PutBucketACL \
  --region ap-guangzhou \
  --Bucket mybucket-1234567890 \
  --ACL private
```

#### List Buckets

```bash
tccli cos GetService --region ap-guangzhou
```

---

### CFW (Cloud Firewall / Security Group)

#### Describe Security Group Rules

```bash
tccli cfw DescribeSecurityGroupPolicies \
  --region ap-guangzhou \
  --PolicyId sg-xxxxx
```

#### Create Security Group Rule

```bash
tccli cfw CreateSecurityGroupRule \
  --region ap-guangzhou \
  --SecurityGroupId sg-xxxxx \
  --Action accept \
  --Protocol TCP \
  --Port 22 \
  --CidrBlock YOUR.IP.ADDRESS/32
```

#### Modify Security Group Rule

```bash
tccli cfw ModifySecurityGroupRule \
  --region ap-guangzhou \
  --RuleId rule-xxxxx \
  --Action drop
```

#### Delete Security Group Rule

```bash
tccli cfw DeleteSecurityGroupRule \
  --region ap-guangzhou \
  --RuleId rule-xxxxx
```

---

### CAM (Cloud Access Management)

#### List Users

```bash
tccli cam ListUsers --region ap-guangzhou
```

#### List User Policies

```bash
tccli cam ListUserPolicies \
  --region ap-guangzhou \
  --SubUin user-xxx
```

#### Attach User Policy

```bash
tccli cam AttachUserPolicy \
  --region ap-guangzhou \
  --PrincipalId user-xxx \
  --PolicyId policy-xxx
```

#### Detach User Policy

```bash
tccli cam DetachUserPolicy \
  --region ap-guanzhou \
  --PrincipalId user-xxx \
  --PolicyId policy-xxx
```

#### Delete Access Key

```bash
tccli cam DeleteAccessKey \
  --region ap-guangzhou \
  --AccessKeyId AKIDxxxxxxxxx
```

---

### Monitor (Cloud Monitor)

#### Create Alarm Policy

```bash
tccli monitor CreateAlarmPolicy \
  --region ap-guangzhou \
  --PolicyName "CVM CPU High" \
  --MonitorType MT_QCE \
  --Period 60 \
  --Conditions.0 '{"MetricName":"CPUUsage","Period":60,"Operator":">","Value":80,"Duration":5}'
```

#### Describe Alarm Policies

```bash
tccli monitor DescribeAlarmPolicies --region ap-guangzhou
```

---

## Working with JSON Parameters

Many tccli commands require JSON parameters. You can pass them:

### Inline (single line)

```bash
tccli cvm RunInstances \
  --ImageId img-xxxxx \
  --InstanceType S5.MEDIUM2 \
  --InstanceCount 1
```

### From file

```bash
tccli cvm RunInstances --region ap-guangzhou --params.json
```

Where `params.json` contains:
```json
{
  "ImageId": "img-xxxxx",
  "InstanceType": "S5.MEDIUM2",
  "InstanceCount": 1
}
```

### Using JSON string

```bash
tccli cvm RunInstances \
  --region ap-guangzhou \
  --ImageId img-xxxxx \
  --InstanceType S5.MEDIUM2 \
  --InstanceCount 1
```

## Filtering Results

### Using JSONPath

```bash
tccli cvm DescribeInstances --region ap-guangzhou | jq '.InstanceSet[].InstanceId'
```

### Using tccli filter

```bash
tccli cvm DescribeInstances \
  --region ap-guangzhou \
  --filter Name=instance-type,Values=S5.MEDIUM2
```

## Output Formats

### JSON (default)

```bash
tccli cvm DescribeInstances --region ap-guangzhou --output json
```

### Table

```bash
tccli cvm DescribeInstances --region ap-guangzhou --output table
```

## Error Handling

Common errors and solutions:

### Authentication Failed
```
Error: AuthFailure
```
**Solution:** Check Secret ID and Secret Key are correct.

### Invalid Region
```
Error: InvalidParameterValue.InvalidRegion
```
**Solution:** Verify region name (e.g., ap-guangzhou, ap-beijing, ap-shanghai).

### Permission Denied
```
Error: UnauthorizedOperation
```
**Solution:** Ensure the account has necessary permissions.

### Resource Not Found
```
Error: ResourceNotFound
```
**Solution:** Verify resource IDs are correct.

## Best Practices

1. **Use environment variables** - Don't hardcode credentials in scripts
2. **Verify before executing** - Always use dry-run mode when available
3. **Check outputs** - Verify command outputs match expectations
4. **Use specific versions** - Specify API version for consistency
5. **Log operations** - Keep a record of all tccli commands executed

## Regions

Common Tencent Cloud regions:

| Region Code | Location |
|-------------|----------|
| ap-guangzhou | Guangzhou |
| ap-shanghai | Shanghai |
| ap-beijing | Beijing |
| ap-chengdu | Chengdu |
| ap-hongkong | Hong Kong |
| ap-singapore | Singapore |
| ap-tokyo | Tokyo |
| ap-seoul | Seoul |
| na-toronto | Toronto |
| na-siliconvalley | Silicon Valley |
| eu-frankfurt | Frankfurt |

## Additional Resources

- [tccli Documentation](https://cloud.tencent.com/document/product/440/6181)
- [Tencent Cloud API Explorer](https://cloud.tencent.com/document/api)
- [tccli GitHub Repository](https://github.com/TencentCloud/tencentcloud-cli)

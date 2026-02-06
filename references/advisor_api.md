# Tencent Cloud Advisor API Reference

This document provides reference information for the Tencent Cloud Advisor API, which is used to fetch risk inspection results.

## API Overview

- **Service Name:** Advisor
- **API Version:** 2020-07-21
- **Endpoint:** advisor.tencentcloudapi.com
- **Documentation:** https://cloud.tencent.com/document/product/1128/51505

## Authentication

All API requests require Tencent Cloud credentials:
- **Secret ID:** Access key identifier
- **Secret Key:** Secret key for signature

Set credentials as environment variables:
```bash
export TENCENTCLOUD_SECRET_ID="your-secret-id"
export TENCENTCLOUD_SECRET_KEY="your-secret-key"
```

## Request Format

### Common Request Parameters

All API requests include these parameters:

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| Action | String | Yes | API action name |
| Version | String | Yes | API version (2020-07-21) |
| Region | String | Yes | Tencent Cloud region (e.g., ap-guangzhou) |
| Timestamp | Integer | Yes | Current Unix timestamp |
| Nonce | Integer | Yes | Random number |
| SecretId | String | Yes | Your Secret ID |
| Signature | String | Yes | Request signature |

## Key API Methods

### DescribeRiskCheckTaskReport

Fetches the risk inspection task report.

**Endpoint:** `POST https://advisor.tencentcloudapi.com`

**Request:**
```json
{
  "Action": "DescribeRiskCheckTaskReport",
  "Version": "2020-07-21",
  "Region": "ap-guangzhou"
}
```

**Response:**
```json
{
  "Response": {
    "RequestId": "request-id-xxx",
    "TotalCount": 25,
    "RiskList": [
      {
        "RiskId": "risk-001",
        "RiskLevel": "Critical",
        "RiskType": "Security",
        "Service": "CVM",
        "ResourceType": "Instance",
        "ResourceId": "ins-xxxxx",
        "Advice": "Remove port 22 from public access",
        "Status": "Pending",
        "LastUpdateTime": "2026-02-06T08:00:00Z"
      }
    ]
  }
}
```

**Response Fields:**

| Field | Type | Description |
|-------|------|-------------|
| RequestId | String | Unique request ID |
| TotalCount | Integer | Total number of risks |
| RiskList | Array | List of risk objects |

**Risk Object Fields:**

| Field | Type | Description |
|-------|------|-------------|
| RiskId | String | Unique risk identifier |
| RiskLevel | String | Risk level: Critical/High/Medium/Low/Info |
| RiskType | String | Type of risk (Security, Configuration, etc.) |
| Service | String | Tencent Cloud service name (CVM, CLB, etc.) |
| ResourceType | String | Type of resource affected |
| ResourceId | String | Resource identifier |
| Advice | String | Remediation suggestion |
| Status | String | Current status (Pending, Fixed, Ignored, etc.) |
| LastUpdateTime | String | Last update timestamp (ISO 8601) |

---

### DescribeRiskCheckTask

Queries risk check task details.

**Endpoint:** `POST https://advisor.tencentcloudapi.com`

**Request:**
```json
{
  "Action": "DescribeRiskCheckTask",
  "Version": "2020-07-21",
  "Region": "ap-guangzhou",
  "TaskId": "task-xxxxx"
}
```

**Response:**
```json
{
  "Response": {
    "RequestId": "request-id-xxx",
    "TaskId": "task-xxxxx",
    "TaskName": "Daily Risk Check",
    "TaskType": "Auto",
    "Status": "Success",
    "RiskCount": {
      "Critical": 5,
      "High": 12,
      "Medium": 8,
      "Low": 0,
      "Info": 0
    },
    "StartTime": "2026-02-06T00:00:00Z",
    "EndTime": "2026-02-06T01:00:00Z"
  }
}
```

**Response Fields:**

| Field | Type | Description |
|-------|------|-------------|
| TaskId | String | Unique task identifier |
| TaskName | String | Task name |
| TaskType | String | Task type (Auto, Manual) |
| Status | String | Task status (Pending, Running, Success, Failed) |
| RiskCount | Object | Risk count by level |
| StartTime | String | Task start time |
| EndTime | String | Task end time |

---

### DescribeRiskCheckTaskList

Lists all risk check tasks.

**Endpoint:** `POST https://advisor.tencentcloudapi.com`

**Request:**
```json
{
  "Action": "DescribeRiskCheckTaskList",
  "Version": "2020-07-21",
  "Region": "ap-guangzhou",
  "Offset": 0,
  "Limit": 20
}
```

**Response:**
```json
{
  "Response": {
    "RequestId": "request-id-xxx",
    "TotalCount": 50,
    "TaskList": [
      {
        "TaskId": "task-xxxxx",
        "TaskName": "Daily Risk Check",
        "TaskType": "Auto",
        "Status": "Success",
        "CreateTime": "2026-02-06T00:00:00Z"
      }
    ]
  }
}
```

**Request Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| Offset | Integer | No | Starting offset (default: 0) |
| Limit | Integer | No | Maximum number of results (default: 20) |

---

## Risk Level Definitions

| Level | Priority | Description | Action Required |
|-------|----------|-------------|-----------------|
| Critical | P0 | Severe security or availability risk | Immediate action |
| High | P1 | Important security or configuration risk | Address soon |
| Medium | P2 | Moderate risk with potential impact | Schedule remediation |
| Low | P3 | Minor risk with limited impact | Address when convenient |
| Info | P4 | Informational, no action required | Review only |

## Common Error Codes

| Code | Description | Resolution |
|------|-------------|------------|
| AuthFailure | Authentication failed | Check Secret ID and Secret Key |
| InvalidParameter | Invalid parameter | Verify request parameters |
| ResourceNotFound | Resource not found | Verify resource IDs |
| UnauthorizedOperation | Unauthorized action | Check IAM permissions |

## Rate Limits

- **QPS Limit:** 20 requests/second per region
- **Daily Quota:** 50,000 requests/day

## Best Practices

1. **Cache Results**: Cache risk check results to avoid redundant API calls
2. **Batch Requests**: Use pagination for large result sets
3. **Handle Errors**: Implement proper error handling and retry logic
4. **Monitor Limits**: Track API usage to avoid hitting rate limits
5. **Secure Credentials**: Never hardcode credentials in code; use environment variables

## SDK Usage

### Python SDK

Install:
```bash
pip3 install tencentcloud-sdk-python
```

Example:
```python
from tencentcloud.common import credential
from tencentcloud.advisor.v20200721 import advisor_client, models

# Initialize credentials
cred = credential.Credential(
    secret_id,
    secret_key
)

# Create client
client = advisor_client.AdvisorClient(cred, "ap-guangzhou")

# Create request
req = models.DescribeRiskCheckTaskReportRequest()

# Send request
resp = client.DescribeRiskCheckTaskReport(req)

# Process response
for risk in resp.RiskList:
    print(f"Risk: {risk.RiskId}, Level: {risk.RiskLevel}")
```

## Additional Resources

- [Advisor API Documentation](https://cloud.tencent.com/document/product/1128)
- [Tencent Cloud SDK GitHub](https://github.com/TencentCloud/tencentcloud-sdk-python)
- [Advisor Best Practices](https://cloud.tencent.com/document/product/1128/51506)

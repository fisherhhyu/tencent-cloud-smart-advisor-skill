# Tencent Cloud Smart Advisor Skill for OpenClaw

一个用于腾讯云智能顾问的 OpenClaw Skill，支持完整的风险巡检、策略查询和自动修复。

## 功能特性

- 📊 **获取风险列表** - 从腾讯云智能顾问获取巡检风险（默认只显示 **High** 和 **Medium** 优先级风险）
- 📋 **查询巡检规则** - 获取并展示智能顾问的巡检规则（策略）
- 🔍 **风险分析** - 按级别、产品类型分析和优先级排序
- 🟢 **健康状态** - 无 High/Medium 风险时显示"Healthy"状态
- 🔧 **自动修复** - 使用 tccli 修复配置类风险（需用户确认）
- 📝 **生成报告** - 生成 Markdown 格式的风险报告
- 🔒 **安全机制** - 所有修复操作都需要用户明确确认

## 核心功能

### 1. 查询巡检规则 (get_strategies.py)
获取智能顾问的巡检规则（策略），了解哪些检查项会被执行。

**功能：**
- 查看所有巡检规则
- 按产品分类（CVM、CLB、COS 等）
- 按风险等级过滤（High, Medium, Low, Info）
- 查看风险条件和修复建议

**使用场景：**
- 了解智能顾问的巡检规则
- 分析哪些风险会被检测
- 预先规划风险修复策略

### 2. 获取风险列表 (get_risks.py)
从智能顾问获取实际的风险巡检结果。

**功能：**
- 获取实际的风险实例
- 按产品、资源类型、风险类型分类
- 默认只显示 High 和 Medium 优先级风险
- 支持按级别、产品过滤
- 无风险时显示"Healthy"状态

**使用场景：**
- 快速风险检查
- 按优先级查看风险
- 查询特定产品的风险
- 查询健康状态

### 3. 综合巡检 (get_full_inspection.py)
同时查询巡检规则和风险实例，提供完整的巡检视图。

**功能：**
- 显示巡检规则和风险实例
- 风险实例关联到对应的巡检规则
- 提供风险详情和修复建议
- 可选择性只显示规则或风险实例

**使用场景：**
- 全面的风险分析
- 理解规则和实际结果的关系
- 完整的风险报告

### 4. 风险修复 (fix_risk.py)
使用 tccli 执行风险修复命令。

**功能：**
- 执行任何 tccli 命令
- 记录修复操作
- 返回执行结果

**使用场景：**
- 修复安全组配置
- 更新 SSL 证书
- 修改网络配置

## 安装 Skill

### 下载 Skill 文件

从 [Releases](releases) 下载最新的 `tencent-cloud-smart-advisor-skill.skill` 文件。

### 安装到 OpenClaw

将 `.skill` 文件复制到 OpenClaw 的 skills 目录：

```bash
# 方法 1：直接复制
cp tencent-cloud-smart-advisor-skill.skill ~/.openclaw/skills/

# 方法 2：系统级安装
sudo cp tencent-cloud-smart-advisor-skill.skill /usr/local/lib/node_modules/openclaw/skills/
```

### 验证安装

重启 OpenClaw 或触发重新加载技能，然后尝试使用：

```
检查我的腾讯云风险
```

## 使用方法

### 1. 查询巡检规则

```
显示腾讯云巡检规则
```

或使用更具体的查询：

```
显示高风险的巡检规则
```

```
显示 CVM 产品的巡检规则
```

**输出示例：**
```
| Strategy ID | Product | Group | Name | Description |
|-------------|---------|-------|------|-------------|
| 131 | redis | 可靠 | 云数据库跨可用区部署 | 检查 Redis 实例是否跨可用区部署... |
| 235 | redis | 可靠 | 云数据库使用基础网络 | 检查 Redis 是否使用基础网络... |

Strategies Summary
============================
Total Strategies: 2

By Risk Level:
  High (1): 1
  Medium (2): 1
  Low (3): 0
  Info (4): 0
```

### 2. 获取风险列表

```
获取腾讯云风险列表
```

**默认行为：**
- ✅ 只显示 **High** 和 **Medium** 优先级风险
- ✅ 过滤掉 Critical 和 Low 级别（减少信息过载）
- ✅ 无 High/Medium 风险时，显示 **"Healthy"** 状态

**高级查询：**

```
获取所有 Critical 风险
```

```
获取 CVM 产品的风险
```

```
显示健康状态（包括所有产品）
```

**输出示例：**
```
找到 5 个高风险和 12 个中等风险。
状态: 7 个产品健康，3 个产品有问题。

| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| High | CVM | Security Group | ins-xxx | Remove port 22 from public access |
| Medium | CLB | SSL Certificate | lb-xxx | Update expired certificate |
```

### 3. 综合巡检

```
综合巡检腾讯云
```

或

```
显示巡检规则和风险
```

**输出示例：**
```
============================================================
 Inspection Strategies (Rules)
============================================================

| Strategy ID | Product | Group | Name | Description |
|-------------|---------|-------|------|-------------|
| 131 | redis | 可靠 | 云数据库跨可用区部署 | 检查 Redis 实例... |

Strategies Summary
============================
Total Strategies: 2

============================================================
 Risk Summary
============================================================
Total Risks: 2
  High:     1
  Medium:   1
  Low:      0
  Info:     0

By Risk Level:
| Level | Level Desc | Risk Type | Resource | Suggestion |
|-------|-----------|-----------|----------|------------|
| High | 高风险 | Security Group | ins-xxx | Remove port 22... |
| Medium | 中风险 | SSL Certificate | lb-xxx | Update expired... |
```

### 4. 修复风险

在确认修复之前，Skill 会：
1. 展示要执行的 tccli 命令
2. 说明命令的作用
3. 请求你的确认
4. 提供对应的巡检规则信息

**示例对话：**
```
User: 修复第一个风险
Codex: 要修复这个风险，我将执行：

tccli cfw ModifySecurityGroupRule --RuleId sg-rule-xxx --Action accept --Protocol TCP --Port 22 --CidrBlock 0.0.0.0/0

这将修改安全组规则以允许指定的流量。
该风险属于策略: 云数据库跨可用区部署
检测条件: Redis 实例未跨可用区部署
风险等级: 中风险
修复建议: 如果业务有较高容灾需求，建议采用跨可用区部署方案...

你想让我执行这个命令吗？(yes/no)

User: yes
Codex: [执行命令]
✅ 成功修复 risk-001。安全组规则已修改。
```

## 脚本功能对比

| 脚本 | 主要功能 | 使用场景 |
|------|---------|---------|
| get_strategies.py | 查询巡检规则 | 了解哪些检查项会被执行 |
| get_risks.py | 获取风险列表 | 快速风险检查 |
| get_full_inspection.py | 综合巡检 | 完整的风险分析 |
| fix_risk.py | 风险修复 | 执行修复操作 |

## 支持的风险类型

### 安全风险
- 安全组配置（开放端口、公网访问）
- SSL/TLS 证书（过期、弱加密）
- IAM 权限（过度授权、未使用的密钥）

### 配置风险
- CVM 实例（过时版本、磁盘空间不足）
- 负载均衡（后端健康检查、协议配置）
- 对象存储（存储桶策略、生命周期规则）

### 运维风险
- 监控告警（缺失告警策略、阈值不当）
- 备份策略（未启用备份、保留期不足）
- 成本优化（闲置资源、使用率低）

## 安全说明

### ⚠️ 重要安全规则

1. **必须用户确认** - 所有修复操作都需要你明确说 "yes" 才会执行
2. **只读操作安全** - 查询和分析不需要确认
3. **写操作需批准** - 任何修改资源的 tccli 命令都需要确认
4. **测试优先** - 建议先在非生产环境测试
5. **保留审计日志** - 所有执行的操作都会被记录

### 何时拒绝执行

如果你请求自动或未确认的修复，Skill 会拒绝：

```
我无法在未获得明确确认的情况下执行修复命令。请查看建议的修复方案并确认每个操作。
```

## 风险级别

腾讯云智能顾问定义的风险级别：

| 级别 | 优先级 | 描述 | 建议操作 | 默认显示 |
|------|--------|------|----------|--------|--------|
| Critical | P0 | 严重安全或可用性风险 | 立即处理 | ❌ 隐藏（使用 --level Critical） |
| High | P1 | 重要安全或配置风险 | 尽快处理 | ✅ 显示 |
| Medium | P2 | 中等风险 | 计划修复 | ✅ 显示 |
| Low | P3 | 低风险 | 适时处理 | ❌ 隐藏（使用 --level all） |
| Info | P4 | 信息性提示 | 仅查看 | ❌ 隐藏（使用 --level all） |
| Healthy | N/A | 资源健康，无问题 | 无需操作 | ✅ 无风险时显示 |

**默认行为：** 只显示 High 和 Medium 风险，无风险时显示 Healthy。

## 高级用法

### 查询所有风险级别

```bash
# 查看所有风险级别（包括 Critical, High, Medium, Low, Info）
python3 scripts/get_risks.py --level all
```

### 查询特定风险级别

```bash
# 只查看 Critical 风险
python3 scripts/get_risks.py --level Critical

# 只查看 High 风险
python3 scripts/get_risks.py --level 1
```

### 查询健康状态

```bash
# 显示健康状态（即使有 High/Medium 风险，也会显示健康产品）
python3 scripts/get_risks.py --healthy-only
```

### 综合巡检

```bash
# 显示巡检规则和 High/Medium 风险
python3 scripts/get_full_inspection.py --show-strategies

# 显示巡检规则和所有风险级别
python3 scripts/get_full_inspection.py --show-strategies --level all

# 按策略过滤
python3 scripts/get_full_inspection.py --show-strategies --strategy-id 131
```

### 查询巡检规则

```bash
# 显示所有巡检规则
python3 scripts/get_strategies.py

# 显示高风险的巡检规则
python3 scripts/get_strategies.py --level 1

# 显示特定分组的规则
python3 scripts/get_strategies.py --group-id 1
```

## 常见问题

### Q: 如何查看所有风险？

A: 直接说「获取腾讯云风险列表」，Skill 会显示 High 和 Medium 风险并按优先级排序。
如需查看所有风险级别，使用 `--level all` 参数。

### Q: 能否自动修复所有风险？

A: 不能。出于安全考虑，每个风险修复都需要你单独确认。这是为了防止误操作。

### Q: tccli 命令是什么？

A: tccli 是腾讯云命令行工具，通过它可以调用腾讯云各个产品的 API。Skill 使用 tccli 来执行修复操作。

### Q: 如何只查看某个产品的风险？

A: 可以说「获取 CVM 产品的风险」或「获取 CLB 的风险」来过滤特定产品。

### Q: 无风险时显示什么？

A: 默认显示 **"Healthy"** 状态，表示资源健康，无需修复。

### Q: 如何查看巡检规则？

A: 使用 `get_strategies.py` 脚本：
```bash
python3 scripts/get_strategies.py
```

或使用综合脚本：
```bash
python3 scripts/get_full_inspection.py --show-strategies
```

### Q: 什么是默认的风险过滤？

A: 默认只显示 **High** 和 **Medium** 优先级风险。
- Critical 风险被过滤（因为较罕见且严重）
- Low 和 Info 风险被过滤（因为不需要立即行动）
- 这样可以专注于需要尽快处理的可操作风险

### Q: 如何查看 Critical 风险？

A: 使用 `--level Critical` 参数：
```bash
python3 scripts/get_risks.py --level Critical
```

### Q: 如何查看所有风险级别？

A: 使用 `--level all` 参数：
```bash
python3 scripts/get_risks.py --level all
```

或使用综合脚本：
```bash
python3 scripts/get_full_inspection.py --level all
```

## 故障排除

### 认证失败

```
Error: AuthFailure
```

**解决方案：** 检查 TENCENTCLOUD_SECRET_ID 和 TENCENTCLOUD_SECRET_KEY 是否正确。

### 区域错误

```
Error: InvalidParameter.InvalidRegion
```

**解决方案：** 设置 TENCENTCLOUD_REGION 环境变量或使用 `--region` 标志。

### 权限不足

```
Error: UnauthorizedOperation
```

**解决方案：** 确认你的账户具有执行相应操作的权限。

### SDK 未安装

```
Error: tencentcloud SDK not installed
```

**解决方案：** 安装 SDK：
```bash
pip3 install tencentcloud-sdk-python
```

## OpenClaw Agent 触发

### 主要触发场景

当用户问以下问题时，OpenClaw agent 会优先调用这个 skill：

- ✅ "检查我的腾讯云风险"
- ✅ "腾讯云智能顾问巡检"
- ✅ "查看我的腾讯云资源风险"
- ✅ "检查腾讯云安全问题"
- ✅ "检查腾讯云配置问题"
- ✅ "获取腾讯云 High 和 Medium 风险"
- ✅ "腾讯云健康状态检查"
- ✅ "显示腾讯云巡检规则"
- ✅ "获取腾讯云巡检规则"
- ✅ "分析腾讯云资源风险"
- ✅ "腾讯云基础设施风险检查"
- ✅ "腾讯云风险评估"

### 高级触发

涉及具体产品或操作时也会触发：

- ✅ "检查 CVM 风险"
- ✅ "检查 CLB 风险"
- ✅ "检查 COS 风险"
- ✅ "修复安全组"
- ✅ "更新 SSL 证书"
- ✅ "查询 Redis 规则"

### 不会触发

- ❌ "检查我的阿里云风险"（不同产品）
- ❌ "我的阿里云状态"（不同产品）
- ❌ 一般性的聊天，没有关键词

## 完整使用流程

### 场景 1：首次风险检查

```
User: 检查我的腾讯云风险
Codex: [运行 get_risks.py]
找到 3 个高风险和 5 个中等风险。
状态: 8 个产品健康，3 个产品有问题。

| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| High | CVM | Security Group | ins-xxx | Remove port 22... |
| High | CLB | SSL Certificate | lb-xxx | Update expired... |
| Medium | VPC | Configuration | vpc-xxx | Enable flow logs... |

User: 显示巡检规则
Codex: [运行 get_strategies.py]
显示 10 条巡检规则：

| Strategy ID | Product | Group | Name | Description |
|-------------|---------|-------|------|-------------|
| 131 | redis | 可靠 | 云数据库跨可用区部署 | 检查 Redis 实例... |

User: 修复第一个风险
Codex: 要修复这个风险，我将执行：

tccli cfw ModifySecurityGroupRule --RuleId sg-rule-xxx --Action accept

该风险属于策略: 云数据库跨可用区部署
检测条件: Redis 实例未跨可用区部署
风险等级: 中风险

你想让我执行这个命令吗？(yes/no)

User: yes
Codex: [执行修复命令]
✅ 成功修复 risk-001。
```

### 场景 2：健康状态检查

```
User: 腾讯云健康状态检查
Codex: [运行 get_risks.py --healthy-only]
健康状态检查:
✅ CVM - Healthy
✅ CLB - Healthy
✅ COS - Healthy
✅ VPC - Healthy
✅ MySQL - Healthy

所有资源都是健康的。
```

### 场景 3：高级风险分析

```
User: 获取所有 Critical 风险
Codex: [运行 get_risks.py --level Critical]
找到 2 个 Critical 风险。

| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| Critical | CVM | Security | ins-xxx | Remove port 80 from public |
| Critical | IAM | Over-privileged | root-account | Remove admin rights |

这些风险需要立即处理！

User: 查看对应的巡检规则
Codex: [运行 get_strategies.py]
显示 Critical 级别的巡检规则：

| Strategy ID | Product | Group | Name | Description |
|-------------|---------|-------|------|-------------|
| 150 | cvm | 安全 | 安全组公网端口 | 检查安全组是否开放公网端口... |
| 200 | iam | 安全 | IAM 权限 | 检查 IAM 权限... |

User: 修复第一个 Critical 风险
Codex: 要修复这个风险，我将执行：

tccli cfw ModifySecurityGroupRule --RuleId sg-rule-xxx --Action drop --Protocol TCP --Port 80

该风险属于策略: 安全组公网端口
检测条件: 安全组开放公网端口
风险等级: 高风险

你想让我执行这个命令吗？(yes/no)

User: yes
Codex: [执行修复命令]
✅ 成功修复 Critical 风险 risk-150。
```

## 更新 Skill

### 自动更新

Skill 提供了 `update.sh` 脚本用于自动更新：

```bash
# 下载最新版本并安装
./update.sh
```

### 手动更新

1. 从 [Releases](releases) 下载最新的 `.skill` 文件
2. 备份旧版本（可选）
3. 将新文件复制到 `~/.openclaw/skills/`
4. 重启 OpenClaw

详细更新说明请参阅 [UPDATE.md](UPDATE.md)。

## 参与贡献

欢迎提交 Issue 和 Pull Request！

如果你发现了 bug 或有新功能建议，请在 GitHub 上创建 Issue。

## 许可证

MIT License

## 相关链接

- [OpenClaw 文档](https://docs.openclaw.ai)
- [腾讯云智能顾问](https://cloud.tencent.com/product/advisor)
- [智能顾问 API - 获取策略](https://cloud.tencent.com/document/api/1264/63110)
- [智能顾问 API - 获取风险实例](https://cloud.tencent.com/document/api/1264/63112)
- [腾讯云 API 文档](https://cloud.tencent.com/document/api)
- [tccli 使用指南](https://cloud.tencent.com/document/product/440/6176)

## 致谢

- OpenClaw 社区
- 腾讯云技术支持

# Tencent Cloud Smart Advisor Skill for OpenClaw

一个用于腾讯云智能顾问的 OpenClaw Skill，支持风险巡检和自动修复。

## 功能特性

- 📊 **获取风险列表** - 从腾讯云智能顾问获取巡检风险（默认只显示 **High** 和 **Medium** 优先级风险）
- 🔍 **风险分析** - 按级别、产品类型分析和优先级排序
- 🟢 **健康状态** - 无 High/Medium 风险时显示"Healthy"状态
- 🔧 **自动修复** - 使用 tccli 修复配置类风险（需用户确认）
- 📝 **生成报告** - 生成 Markdown 格式的风险报告
- 🔒 **安全机制** - 所有修复操作都需要用户明确确认

## 前置要求

### 安装依赖

```bash
# 安装腾讯云 Python SDK
pip3 install tencentcloud-sdk-python

# 安装 tccli（腾讯云命令行工具）
pip3 install tccli
```

### 配置腾讯云凭据

设置环境变量（推荐方式）：

```bash
export TENCENTCLOUD_SECRET_ID="your-secret-id"
export TENCENTCLOUD_SECRET_KEY="your-secret-key"
export TENCENTCLOUD_REGION="ap-guangzhou"
```

或者配置 tccli：

```bash
tccli configure set secretId YOUR_SECRET_ID
tccli configure set secretKey YOUR_SECRET_KEY
tccli configure set region ap-guangzhou
```

## 安装 Skill

### 下载 Skill 文件

从 [Releases](releases) 下载最新的 `tencent-cloud-smart-advisor-skill.skill` 文件。

### 安装到 OpenClaw

将 `.skill` 文件复制到 OpenClaw 的 skills 目录：

```bash
# 方法 1：直接复制
cp tencent-cloud-smart-advisor-skill.skill ~/.openclaw/skills/

# 方法 2：如果使用系统级安装
sudo cp tencent-cloud-smart-advisor-skill.skill /usr/local/lib/node_modules/openclaw/skills/
```

### 验证安装

重启 OpenClaw 或触发重新加载技能，然后尝试使用：

```
检查我的腾讯云风险
```

## 使用方法

### 1. 获取风险列表

```
获取腾讯云智能顾问风险列表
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

### 2. 查看风险详情

Skill 会以 Markdown 表格形式展示风险：

| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| High | CVM | Security Group | ins-xxx | Remove port 22 from public access |
| Medium | CLB | SSL Certificate | lb-xxx | Update expired certificate |

### 3. 修复风险

在确认修复之前，Skill 会：
1. 展示要执行的 tccli 命令
2. 说明命令的作用
3. 请求你的确认

**示例对话：**

```
User: 检查我的腾讯云风险
Codex: [Running get_risks.py]
找到 5 个高风险和 12 个中等风险。
状态: 7 个产品健康，3 个产品有问题。

| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| High | CVM | Security Group | ins-xxx | Remove port 22 from public access |
| Medium | CLB | Configuration | lb-xxx | Enable HTTP/3 |

User: 修复第一个风险
Codex: 要修复这个风险，我将运行：

tccli cfw ModifySecurityGroupRule --RuleId sg-rule-xxx --Action accept

这将修改安全组规则以允许指定的流量。
你想让我执行这个命令吗？(yes/no)

User: yes
Codex: [执行命令]
✅ 成功修复 risk-001。安全组规则已修改。
```

## 风险过滤逻辑

### 默认过滤策略

**Skill 默认行为：**
- 🎯 只显示 **High** 和 **Medium** 优先级风险
- 🟢 无风险时，显示 **"Healthy"** 状态
- 🚫 过滤掉 **Critical** 和 **Low** 级别（减少信息过载）

**原因：**
- High 和 Medium 是最需要立即处理的可操作风险
- 避免用户被过多低优先级风险淹没
- 提供更清晰的行动优先级

### 高级用法

用户可以通过参数查看所有级别：

```bash
# 查看所有 Critical 风险
python3 scripts/get_risks.py --level Critical

# 查看所有风险（包括 Critical, High, Medium, Low, Info）
python3 scripts/get_risks.py --level all
```

### 健康状态查询

当资源无 High/Medium 风险时，显示健康状态：

```bash
# 显示健康状态（即使有 High/Medium 风险，也会显示健康产品）
python3 scripts/get_risks.py --healthy-only
```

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

| 级别 | 优先级 | 描述 | 建议操作 |
|------|--------|------|----------|----------|
| Critical | P0 | 严重安全或可用性风险 | 立即处理 |
| High | P1 | 重要安全或配置风险 | 尽快处理 |
| Medium | P2 | 中等风险 | 计划修复 |
| Low | P3 | 低风险 | 适时处理 |
| Info | P4 | 信息性提示 | 仅查看 |

**Skill 默认只显示 High 和 Medium 级别的风险。**

## 常见问题

### Q: 如何查看所有风险？

A: 直接说「获取腾讯云风险列表」，Skill 会显示 High 和 Medium 风险并按优先级排序。

### Q: 能否自动修复所有风险？

A: 不能。出于安全考虑，每个风险修复都需要你单独确认。这是为了防止误操作。

### Q: tccli 命令是什么？

A: tccli 是腾讯云命令行工具，通过它可以调用腾讯云各个产品的 API。Skill 使用 tccli 来执行修复操作。

### Q: 如何只查看某个产品的风险？

A: 可以说「获取 CVM 产品的风险」或「获取 CLB 的风险」来过滤特定产品。

### Q: 无风险时显示什么？

A: 默认显示 **"Healthy"** 状态，表示资源健康，无需修复。

### Q: 如何查看所有风险级别？

A: 使用参数：
- `--level all` - 查看所有风险级别
- `--level Critical` - 只查看 Critical 风险
- `--level all` - 查看包括 Critical 在内的所有风险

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

**解决方案：** 设置 TENCENTCLOUD_REGION 环境变量或使用正确的区域代码（如 ap-guangzhou、ap-beijing）。

### 权限不足

```
Error: UnauthorizedOperation
```

**解决方案：** 确认你的账户具有执行相应操作的权限。

## 更新 Skill

### 自动更新

Skill 提供了 `update.sh` 脚本用于自动更新：

```bash
# 下载最新版本并安装
./update.sh
```

更新脚本会：
1. 检查当前版本
2. 从 GitHub 获取最新版本
3. 下载新的 `.skill` 文件
4. 备份旧版本
5. 安装新版本
6. 重启 OpenClaw

详细说明请参阅 [UPDATE.md](UPDATE.md)。

### 手动更新

1. 从 [Releases](releases) 下载最新的 `.skill` 文件
2. 备份旧版本（可选）
3. 将新文件复制到 `~/.openclaw/skills/`
4. 重启 OpenClaw

## 参与贡献

欢迎提交 Issue 和 Pull Request！

如果你发现了 bug 或有新功能建议，请在 GitHub 上创建 Issue。

## 许可证

MIT License

## 相关链接

- [OpenClaw 文档](https://docs.openclaw.ai)
- [腾讯云智能顾问](https://cloud.tencent.com/product/advisor)
- [腾讯云 API 文档](https://cloud.tencent.com/document/api)
- [tccli 使用指南](https://cloud.tencent.com/document/product/440/6181)

## 致谢

- OpenClaw 社区
- 腾讯云技术支持

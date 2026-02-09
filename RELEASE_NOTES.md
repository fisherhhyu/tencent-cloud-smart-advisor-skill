# 🚀 Release v1.0.3 - Update README.md and Risk Filtering Logic

## 📝 What's New

### 1. README.md 全面更新

**改进：**
- 📖 添加了风险过滤逻辑的详细说明
- 📖 添加了高级用法示例（--level 和 --healthy-only）
- 📖 更新了 FAQ 部分，回答常见问题
- 📖 添加了 OpenClaw agent 触发关键词说明
- 📖 更新了所有使用示例，反映新的默认行为

**新增内容：**
- 默认风险过滤策略说明
- 健康状态显示机制说明
- 高级查询参数示例
- 触发关键词列表

### 2. 风险过滤逻辑优化

**改进：**
- 🎯 默认只显示 **High** 和 **Medium** 优先级风险
- 🟢 无 High/Medium 风险时，显示 **"Healthy"** 状态
- 🚫 过滤掉 Critical 和 Low 级别（减少信息过载）
- ✨ 添加 `--healthy-only` 参数，用于只查询健康状态

**用户体验改进：**
- 📊 更清晰的风险列表（只显示可操作的风险）
- 🏥 更明确的状态指示（Healthy vs 有风险）
- 🎛 更容易决策（知道优先处理哪些风险）
- 🤖 更好的 agent 触发（明确的关键词）

### 3. OpenClaw Agent 优化触发

**新增触发关键词：**
- "检查我的腾讯云风险" ✅
- "腾讯云智能顾问巡检" ✅
- "查看我的腾讯云资源风险" ✅
- "检查腾讯云安全问题" ✅
- "检查腾讯云配置问题" ✅
- "获取腾讯云High和Medium风险" ✅
- "腾讯云健康状态检查" ✅
- "分析腾讯云资源风险" ✅
- "腾讯云基础设施风险检查" ✅

**效果：**
- 🎯 当用户问及腾讯云风险/问题时，优先调用此 skill
- 📖 清晰的描述提高了匹配权重
- 🎨 专注于 High/Medium 优先级，更符合实际需求

---

## 📋 Default Behavior Explanation

### 风险过滤策略

**默认行为：**
```
运行: python3 scripts/get_risks.py
显示: High 和 Medium 优先级风险
过滤: Critical 和 Low 风险级别
状态: 无风险时显示 "Healthy"
```

**原因：**
- High 和 Medium 是最需要立即处理的可操作风险
- 避免用户被低优先级风险淹没
- 提供更清晰的行动优先级

### 高级查询

**查看所有风险级别：**
```bash
python3 scripts/get_risks.py --level all
```

**只查看 Critical 风险：**
```bash
python3 scripts/get_risks.py --level Critical
```

**显示健康状态：**
```bash
python3 scripts/get_risks.py --healthy-only
```

---

## 🔄 Files Updated

### 主要文件

- `README.md` - 全面更新，反映最新风险过滤逻辑
  - 添加默认行为说明
  - 添加高级用法示例
  - 更新 FAQ
  - 添加触发关键词说明
  - 优化所有示例

### Skill 文件

- `tencent-cloud-smart-advisor-skill.skill` - 重新打包，包含更新的 README

### 依赖文件

- `scripts/get_risks.py` - 已在 v1.0.1 更新（本次无变化）
- `SKILL.md` - 已在 v1.0.1 更新（本次无变化）

---

## 🆕 New Default Behavior

### 运行示例

**示例 1: 默认查询（推荐）**
```bash
python3 scripts/get_risks.py
```

**输出：**
```
找到 5 个高风险和 12 个中等风险。
状态: 7 个产品健康，3 个产品有问题。

| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| High | CVM | Security Group | ins-xxx | Remove port 22 from public access |
| Medium | CLB | SSL Certificate | lb-xxx | Update expired certificate |
| Healthy | COS | - | - | All resources are healthy |
```

**示例 2: 查看健康状态**
```bash
python3 scripts/get_risks.py --healthy-only
```

**输出：**
```
健康状态检查:
✅ COS - Healthy
✅ VPC - Healthy
✅ MySQL - Healthy
```

---

## 🎯 Use Cases

### 用例 1: 快速风险检查

**用户：** "检查我的腾讯云风险"

**Agent：** [运行 get_risks.py]
找到 3 个高风险和 5 个中等风险。

| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| High | CVM | Security Group | ins-abc123 | Remove port 22 from public access |
| High | CLB | SSL Certificate | lb-def456 | Update expired certificate |
| Medium | VPC | Configuration | vpc-xyz789 | Enable flow logs |

你想让我帮你修复哪个风险？

### 用例 2: 健康状态检查

**用户：** "腾讯云健康状态检查"

**Agent：** [运行 get_risks.py --healthy-only]
健康状态检查:
✅ CVM - Healthy
✅ CLB - Healthy
✅ COS - Healthy
✅ VPC - Healthy
✅ MySQL - Healthy

所有资源都是健康的。

### 用例 3: 高级查询

**用户：** "查看所有 Critical 风险"

**Agent：** [运行 get_risks.py --level Critical]
找到 2 个 Critical 风险。

| Level | Product | Risk Type | Resource | Suggestion |
|-------|---------|-----------|----------|------------|
| Critical | CVM | Security Group | ins-xyz789 | Remove port 80 from public access |
| Critical | IAM | Over-privileged | root-account | Remove admin rights from root |

这些风险需要立即处理！

---

## 🐛 Fixed Issues

- ✅ 修复：README.md 没有反映最新的风险过滤逻辑
- ✅ 修复：缺少高级用法的示例
- ✅ 修复：FAQ 没有解释默认行为
- ✅ 修复：缺少 OpenClaw agent 触发说明

---

## 🚀 Improvements

### 用户体验

- 📖 更清晰的默认行为说明
- 📖 更好的高级用法示例
- 📖 更全面的 FAQ
- 📖 更高的 OpenClaw agent 触发优先级

### 文档质量

- 📖 详细的默认行为解释
- 📖 完整的参数说明
- 📖 真实的对话示例
- 📖 清晰的触发关键词列表

---

## 📦 Installation

### 从源码安装

```bash
# 克隆仓库
git clone https://github.com/fisherhhyu/tencent-cloud-smart-advisor-skill.git
cd tencent-cloud-smart-advisor-skill

# 构建 skill 文件
./build.sh

# 安装到 OpenClaw
cp tencent-cloud-smart-advisor-skill.skill ~/.openclaw/skills/

# 重启 OpenClaw
sudo systemctl restart openclaw
```

### 使用自动更新

```bash
# 下载更新脚本
cp update.sh ~/.openclaw/skills/

# 运行更新
cd ~/.openclaw/skills
./update.sh
```

---

## 📊 Technical Details

### 风险过滤算法

```python
# 默认过滤规则
if not risk_level and not product and not healthy_only:
    # 只包含 High 和 Medium 风险
    if risk['level'] not in ['High', 'Medium']:
        continue
```

### 健康状态对象

```python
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
```

---

## 🔒 Known Issues

None

---

## 🙏 Credits

- OpenClaw 社区
- 腾讯云智能顾问团队

---

## 📄 License

MIT License

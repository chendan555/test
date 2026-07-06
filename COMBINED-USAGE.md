# Superpowers + Mattpocock + Agents 结合使用指南

> 本文档详细说明三大技能框架如何协同工作，以及自动调用机制。

---

## 🎯 三大框架概览

| 框架 | 数量 | 类型 | 触发方式 |
|------|------|------|---------|
| **superpowers-zh** | 20 个 | 方法论 Skills | 自动/手动 |
| **mattpocock/skills** | 11 个 | 工程 Skills | 手动 |
| **agency-agents-zh** | 104 个 | 专家 Agents | 手动/自动 |

---

## 🔄 自动调用机制

### 1. Skills 自动触发（基于上下文）

**触发规则**：当用户输入的任务与某个 skill 的描述匹配时，会自动触发。

**示例**：
```
用户：我想给应用添加用户认证功能

# 自动触发 /brainstorming
AI：[自动调用 brainstorming skill]
好的，让我先和你一起探索这个功能的设计...
```

**配置位置**：每个 SKILL.md 的 `description` 字段

```yaml
---
name: brainstorming
description: "在任何创造性工作之前必须使用此技能——创建功能、构建组件、添加功能或修改行为。"
---
```

### 2. Skills 自动调用 Agents

**某些 skills 会自动调用相关的 agents**：

#### dispatching-parallel-agents
```yaml
---
name: dispatching-parallel-agents
description: 当面对 2 个以上可以独立进行、无共享状态或顺序依赖的任务时使用
---
```

**自动调用示例**：
```
用户：帮我同时修复这三个独立的 bug

AI：[自动调用 dispatching-parallel-agents]
好的，我会并行分派多个 agent：
- Agent 1: 修复用户模块 bug
- Agent 2: 修复订单模块 bug
- Agent 3: 修复支付模块 bug
```

#### subagent-driven-development
```yaml
---
name: subagent-driven-development
description: 当在当前会话中执行包含独立任务的实现计划时使用
---
```

**自动调用示例**：
```
用户：按照这个计划实现功能

AI：[自动调用 subagent-driven-development]
好的，我会为每个任务分派子智能体：
1. 分派实现子智能体
2. 执行两阶段审查
3. 汇总结果
```

#### workflow-runner
```yaml
---
name: workflow-runner
description: "当用户提供 .yaml 工作流文件或要求多角色协作完成任务时触发。"
---
```

**自动调用示例**：
```
用户：用产品经理和架构师一起评审这个 PRD

AI：[自动调用 workflow-runner]
好的，让我运行多角色工作流：
1. 产品经理：分析需求
2. 架构师：评估技术方案
3. 汇总结论
```

---

## 🛠️ 手动调用机制

### 1. 手动调用 Skills

**通过 `/skill-name` 命令**：

```
用户：/brainstorming
我想设计一个电商系统

AI：[加载 brainstorming skill]
好的，让我先了解需求...
```

**通过 Skill 工具**：

```python
# AI 自动调用
Skill({
  "skill": "tdd",
  "args": "实现用户登录功能"
})
```

### 2. 手动调用 Agents

**通过 Agent 工具**：

```python
# 调用后端架构师
Agent({
  "subagent_type": "engineering-backend-architect",
  "prompt": "设计一个微服务架构"
})

# 调用 UI 设计师
Agent({
  "subagent_type": "design-ui-designer",
  "prompt": "设计一个仪表盘界面"
})
```

**通过自然语言**：

```
用户：帮我以后端架构师的视角设计这个系统

AI：[调用 Agent tool]
{
  "subagent_type": "engineering-backend-architect",
  "prompt": "设计一个微服务架构"
}
```

---

## 🔗 三者协同工作流程

### 场景 1：完整开发流程

```
用户：我想给应用添加购物车功能

# 第 1 步：自动触发 brainstorming
AI：[自动调用 /brainstorming]
让我先了解需求：
1. 购物车需要支持哪些商品类型？
2. 未登录用户能否使用购物车？
...

# 第 2 步：自动触发 grill-me ⬅️ 严格审查设计
AI：[自动调用 /grill-me]
让我严格审查这个设计方案：
- 幂等性如何保证？
- 并发冲突怎么处理？
- 库存不足时如何回滚？
...

# 第 3 步：自动触发 writing-plans
AI：[自动调用 /writing-plans]
好的，让我制定实现计划：
1. 设计阶段
2. 开发阶段
3. 测试阶段
...

# 第 4 步：手动调用 tdd
用户：/tdd
AI：[手动调用 /tdd]
好，我们用 TDD 来实现：
1. 先写测试用例
2. 运行测试（失败）
3. 实现代码让测试通过
4. 重构优化
...

# 第 5 步：自动触发 verification-before-completion
AI：[自动调用 /verification-before-completion]
让我验证一下：
1. 运行单元测试
2. 检查代码覆盖率
3. 验证功能完整性
...
```

### 场景 2：多角色协作

```
用户：用产品经理和架构师一起评审这个 PRD

# 自动触发 workflow-runner
AI：[自动调用 /workflow-runner]
好的，让我运行多角色工作流：

# Agent 1: 产品经理
产品经理：
- 分析需求完整性
- 评估用户体验
- 识别风险点

# Agent 2: 架构师
架构师：
- 评估技术可行性
- 设计系统架构
- 识别技术债务

# 汇总结论
综合评审意见：
- 需求完整性：通过
- 技术可行性：通过
- 建议：增加缓存设计
...
```

### 场景 3：并行任务处理

```
用户：帮我同时修复这三个独立的 bug

# 自动触发 dispatching-parallel-agents
AI：[自动调用 /dispatching-parallel-agents]
好的，我会并行分派多个 agent：

# Agent 1: 后端架构师
后端架构师：
- 分析用户模块 bug
- 修复数据库查询问题
- 验证修复效果

# Agent 2: 前端开发者
前端开发者：
- 分析订单模块 bug
- 修复 UI 显示问题
- 验证修复效果

# Agent 3: API 测试员
API 测试员：
- 分析支付模块 bug
- 修复接口调用问题
- 验证修复效果

# 汇总结果
所有 bug 已修复：
✅ 用户模块：修复完成
✅ 订单模块：修复完成
✅ 支付模块：修复完成
...
```

---

## 📊 触发优先级

### 1. 用户指令（最高优先级）

```
用户：不要用 TDD，直接实现

AI：[忽略 /tdd skill]
好的，直接实现...
```

### 2. Skills 触发（中等优先级）

```
用户：我想添加用户认证

AI：[自动触发 /brainstorming]
让我先了解需求...
```

### 3. 默认行为（最低优先级）

```
用户：帮我写个函数

AI：[直接实现]
好的，这是一个示例函数...
```

---

## 🎯 自动触发规则

### 触发条件

| 关键词 | 触发的 Skill |
|--------|-------------|
| "设计"、"规划"、"架构" | /brainstorming |
| "测试"、"TDD" | /tdd |
| "调试"、"bug"、"修复" | /systematic-debugging |
| "审查"、"review" | /requesting-code-review |
| "并行"、"同时"、"多个" | /dispatching-parallel-agents |
| "工作流"、"多角色" | /workflow-runner |

### 不触发条件

- 简单的单行命令
- 明确的手动调用
- 已经在执行某个 skill

---

## 💡 实际业务场景

### 场景 1：电商系统开发

```
用户：我们需要开发一个电商系统

# 自动触发
brainstorming → writing-plans → tdd → verification-before-completion

# 手动调用
/brainstorming（设计阶段）
/grill-me（审查设计）
/tdd（实现阶段）
/verification-before-completion（验证阶段）

# 自动调用 Agents
- 后端架构师：设计系统架构
- UI 设计师：设计用户界面
- 数据工程师：设计数据模型
- 测试工程师：编写测试用例
```

### 场景 2：紧急修复

```
用户：生产环境出现紧急 bug

# 自动触发
systematic-debugging → verification-before-completion

# 手动调用
/systematic-debugging（调试阶段）
/verification-before-completion（验证阶段）

# 自动调用 Agents
- 后端架构师：分析问题根源
- 安全工程师：评估安全风险
```

### 场景 3：多团队协作

```
用户：需要协调前端、后端、测试三个团队

# 自动触发
workflow-runner → dispatching-parallel-agents

# 手动调用
/workflow-runner（运行工作流）
/dispatching-parallel-agents（并行任务）

# 自动调用 Agents
- 项目牧羊人：协调团队
- 前端开发者：实现 UI
- 后端架构师：设计 API
- 测试工程师：编写测试
```

---

## 🔧 配置说明

### CLAUDE.md 配置

```markdown
## 核心规则

1. **收到任务时，先检查是否有匹配的 skill** — 哪怕只有 1% 的可能性也要检查
2. **设计先于编码** — 收到功能需求时，先用 brainstorming skill 做需求分析
3. **测试先于实现** — 写代码前先写测试（TDD）
4. **验证先于完成** — 声称完成前必须运行验证命令

## 可用 Skills

### 方法论 Skills (superpowers-zh)
- **brainstorming**: 头脑风暴，将想法转化为设计
- **tdd**: 测试驱动开发
...

### 工程技能 (mattpocock/skills)
- **diagnose**: 诊断问题
- **grill-me**: 严格审查计划或设计
...

## 如何使用

当任务匹配某个 skill 时，使用 `Skill` 工具加载对应 skill 并严格遵循其流程。
```

### settings.json 配置

```json
{
  "permissions": {
    "allow": [
      "Skill(*)",
      "Agent(*)",
      "Bash(*)",
      "Read(*)",
      "Edit(*)",
      "Write(*)"
    ]
  }
}
```

---

## 📋 使用流程图

```
用户输入
  ↓
检查是否有匹配的 skill
  ↓
有 → 自动触发 skill
  ↓
skill 内部可能调用 agents
  ↓
执行任务
  ↓
验证结果
  ↓
完成
```

---

## 💡 最佳实践

### 1. 优先使用自动触发

```
# ✅ 好：让系统自动判断
用户：我想添加用户认证
AI：[自动触发 /brainstorming]

# ❌ 不好：手动指定（除非明确需要）
用户：/brainstorming
我想添加用户认证
```

### 2. 复杂任务使用多 agents

```
# ✅ 好：多角色协作
用户：用产品经理和架构师一起评审
AI：[自动调用 workflow-runner]

# ❌ 不好：单角色处理复杂任务
用户：帮我评审这个 PRD
AI：[只调用一个 agent]
```

### 3. 并行任务使用并行 agents

```
# ✅ 好：并行处理
用户：帮我同时修复这三个 bug
AI：[自动调用 /dispatching-parallel-agents]

# ❌ 不好：串行处理并行任务
用户：帮我修复这三个 bug
AI：[一个一个修复]
```

---

## 🎯 场景速查表

| 场景 | 自动触发 | 手动调用 | 调用 Agents |
|------|---------|---------|------------|
| 新功能设计 | brainstorming | /brainstorming | 后端架构师、UI 设计师 |
| 实现功能 | tdd | /tdd | 开发者、测试工程师 |
| 调试问题 | systematic-debugging | /systematic-debugging | 架构师、安全工程师 |
| 代码审查 | requesting-code-review | /requesting-code-review | 审查员 |
| 多角色协作 | workflow-runner | /workflow-runner | 多个 agents |
| 并行任务 | dispatching-parallel-agents | /dispatching-parallel-agents | 多个 agents |
| 项目管理 | - | /writing-plans | 项目牧羊人 |

---

**最后更新**: 2026-05-23

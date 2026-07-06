# Skills 使用场景指南

> 本文档详细介绍了 superpowers-zh + mattpocock/skills 的所有使用场景和实际业务示例。

---

## 📋 Skills 分类总览

### 方法论 Skills (superpowers-zh) - 20 个
- brainstorming
- chinese-code-review
- chinese-commit-conventions
- chinese-documentation
- chinese-git-workflow
- dispatching-parallel-agents
- executing-plans
- finishing-a-development-branch
- mcp-builder
- receiving-code-review
- requesting-code-review
- subagent-driven-development
- systematic-debugging
- test-driven-development
- using-git-worktrees
- using-superpowers
- verification-before-completion
- workflow-runner
- writing-plans
- writing-skills

### 工程技能 (mattpocock/skills) - 11 个
- diagnose
- grill-me
- grill-with-docs
- improve-codebase-architecture
- prototype
- setup-matt-pocock-skills
- tdd
- to-issues
- to-prd
- triage
- zoom-out

---

## 📋 项目规划阶段

### /brainstorming - 头脑风暴
**使用场景**：有新想法，需要探索和设计

**示例**：
```
用户：我想给应用加个暗黑模式

AI：/brainstorming
让我先了解需求：
1. 暗黑模式需要支持哪些颜色方案？
2. 是否需要跟随系统主题？
3. 用户能否自定义？
...
```

**适用情况**：
- ✅ 新功能设计
- ✅ 架构重构规划
- ✅ 技术方案选型
- ❌ 简单的 bug 修复（不需要）

---

### /writing-plans - 编写计划
**使用场景**：需要制定详细的实现计划

**示例**：
```
用户：帮我规划用户认证功能的实现步骤

AI：/writing-plans
好的，我来制定实现计划：
1. 设计阶段：需求分析、架构设计
2. 开发阶段：TDD 实现核心功能
3. 测试阶段：单元测试、集成测试
4. 部署阶段：灰度发布、监控告警
...
```

---

### /grill-me - 严格审查
**使用场景**：需要严格审查设计方案

**示例**：
```
用户：审查一下我的电商订单架构设计

AI：/grill-me
让我严格审查这个设计：
- 幂等性如何保证？
- 并发冲突怎么处理？
- 异常情况如何回滚？
...
```

**适用情况**：
- ✅ 架构设计评审
- ✅ 技术方案验证
- ✅ 安全设计检查
- ❌ 已经实现的代码（用 /requesting-code-review）

---

### /grill-with-docs - 带文档审查
**使用场景**：结合项目文档审查设计

**示例**：
```
用户：基于现有代码审查这个新模块设计

AI：/grill-with-docs
让我结合项目文档审查：
- 与现有模块的边界是否清晰？
- 数据模型是否一致？
- API 设计是否统一？
...
```

---

### /zoom-out - 全局视角
**使用场景**：需要从全局视角审视项目

**示例**：
```
用户：帮我看看这个项目的整体架构

AI：/zoom-out
让我从全局视角分析：
- 项目分层是否合理？
- 模块依赖是否清晰？
- 技术债务有哪些？
...
```

---

## 💻 开发阶段

### /tdd - 测试驱动开发
**使用场景**：用 TDD 方式开发功能

**示例**：
```
用户：用 TDD 实现用户登录功能

AI：/tdd
好，我们用 TDD 来实现：
1. 先写测试用例
   - 测试正常登录
   - 测试密码错误
   - 测试用户不存在
2. 运行测试（失败）
3. 实现代码让测试通过
4. 重构优化
...
```

**Red-Green-Refactor 循环**：
- 🔴 Red：写失败的测试
- 🟢 Green：写最少的代码让测试通过
- 🔵 Refactor：重构代码保持测试通过

---

### /test-driven-development - TDD（superpowers 版）
**使用场景**：同 /tdd，但使用 superpowers 的流程

---

### /diagnose - 诊断问题
**使用场景**：遇到 bug 需要诊断

**示例**：
```
用户：这个测试为什么总是失败？

AI：/diagnose
让我诊断问题：
1. 运行测试查看错误信息
2. 检查测试数据准备
3. 分析依赖的 mock
4. 定位问题根源
...
```

---

### /systematic-debugging - 系统调试
**使用场景**：系统化调试复杂问题

**示例**：
```
用户：生产环境出现偶发性崩溃

AI：/systematic-debugging
让我系统地分析：
1. 收集崩溃日志
2. 分析堆栈信息
3. 检查内存使用
4. 复现问题场景
5. 定位并修复
...
```

**调试步骤**：
1. **复现**：确认问题可以复现
2. **隔离**：缩小问题范围
3. **分析**：找到根本原因
4. **修复**：实施修复方案
5. **验证**：确认修复有效

---

### /prototype - 原型开发
**使用场景**：快速原型验证

**示例**：
```
用户：帮我做个实时聊天功能的原型

AI：/prototype
让我快速构建原型：
1. 集成 WebSocket
2. 实现消息收发
3. 构建简单 UI
4. 验证核心功能
...
```

**适用情况**：
- ✅ 技术可行性验证
- ✅ 快速展示想法
- ✅ 用户反馈收集
- ❌ 生产级实现（用 /tdd）

---

## 🔍 代码审查阶段

### /requesting-code-review - 请求审查
**使用场景**：完成开发，请求审查

**示例**：
```
用户：我刚实现了支付功能，帮我审查一下

AI：/requesting-code-review
让我审查你刚写的代码：
- 代码逻辑是否正确？
- 是否有安全隐患？
- 性能是否合理？
...
```

---

### /receiving-code-review - 接收反馈
**使用场景**：收到审查反馈，需要理解

**示例**：
```
用户：reviewer 说我的代码有并发问题，帮我分析一下

AI：/receiving-code-review
让我分析这个反馈：
- 什么场景会有并发？
- 现有代码如何处理的？
- 如何修复这个问题？
...
```

---

### /chinese-code-review - 中文审查
**使用场景**：用中文进行代码审查

**示例**：
```
用户：用中文 review 这个 PR

AI：/chinese-code-review
让我用中文审查这个 PR：
- 代码逻辑是否清晰？
- 命名是否规范？
- 是否有性能问题？
...
```

**审查分级**：
- 🔴 必须修复：逻辑错误、安全漏洞
- 🟡 建议修改：性能问题、代码规范
- 🟢 仅供参考：风格建议、优化建议

---

## 🚀 发布阶段

### /finishing-a-development-branch - 完成分支
**使用场景**：完成开发，准备合并

**示例**：
```
用户：这个功能分支开发完了，怎么处理？

AI：/finishing-a-development-branch
让我帮你完成这个分支：
1. 运行所有测试
2. 检查代码覆盖率
3. 生成变更日志
4. 选择合并方式
...
```

**选项**：
- 合并到主分支
- 创建 PR
- 清理分支

---

### /verification-before-completion - 完成前验证
**使用场景**：提交前验证

**示例**：
```
用户：代码写完了，准备提交

AI：/verification-before-completion
让我验证一下：
1. 运行单元测试
2. 运行集成测试
3. 检查代码规范
4. 验证功能完整性
...
```

**验证清单**：
- ✅ 所有测试通过
- ✅ 代码覆盖率达标
- ✅ 无 lint 错误
- ✅ 文档已更新

---

### /to-prd - 生成 PRD
**使用场景**：生成产品需求文档

**示例**：
```
用户：把这个对话整理成 PRD

AI：/to-prd
让我生成 PRD 文档：
1. 需求背景
2. 功能描述
3. 技术方案
4. 实现计划
...
```

---

### /to-issues - 转换为 Issues
**使用场景**：转换为 issue 列表

**示例**：
```
用户：把这个计划拆分成 issues

AI：/to-issues
让我把计划拆分成独立的 issues：
- Issue 1: 用户认证模块
- Issue 2: 权限管理模块
- Issue 3: 审计日志模块
...
```

---

## 🔧 工具配置

### /mcp-builder - MCP 构建
**使用场景**：构建 MCP 服务器

**示例**：
```
用户：帮我构建一个连接数据库的 MCP 工具

AI：/mcp-builder
让我构建 MCP 服务器：
1. 设计工具接口
2. 实现数据库连接
3. 添加错误处理
4. 生成文档
...
```

---

### /writing-skills - 编写技能
**使用场景**：创建新的 skill

**示例**：
```
用户：帮我写个数据库迁移的 skill

AI：/writing-skills
让我创建这个 skill：
1. 定义 skill 名称和描述
2. 编写使用流程
3. 添加示例
4. 测试验证
...
```

---

### /workflow-runner - 工作流运行
**使用场景**：运行工作流

**示例**：
```
用户：执行这个 YAML 工作流

AI：/workflow-runner
让我执行工作流：
1. 解析 YAML 配置
2. 初始化各个 Agent
3. 执行任务流程
4. 汇总结果
...
```

---

### /dispatching-parallel-agents - 并行调度
**使用场景**：并行处理多个任务

**示例**：
```
用户：同时处理这几个独立任务

AI：/dispatching-parallel-agents
让我并行调度：
- Agent 1: 处理用户模块
- Agent 2: 处理订单模块
- Agent 3: 处理支付模块
...
```

---

### /subagent-driven-development - 子代理开发
**使用场景**：用子代理执行实现计划

**示例**：
``
用户：按这个计划实现功能

AI：/subagent-driven-development
让我用子代理执行：
1. 分配任务给子代理
2. 监控执行进度
3. 收集执行结果
4. 汇总报告
...
```

---

## 🌐 中文场景

### /chinese-documentation - 中文文档
**使用场景**：编写中文文档

**示例**：
```
用户：帮我写中文 README

AI：/chinese-documentation
让我编写中文文档：
1. 项目介绍
2. 快速开始
3. 功能特性
4. 使用示例
...
```

**排版规范**：
- 中英文之间加空格
- 全角标点符号
- 术语保留英文

---

### /chinese-commit-conventions - 中文提交规范
**使用场景**：配置中文提交格式

**示例**：
```
用户：配置中文 commit 格式

AI：/chinese-commit-conventions
让我配置提交规范：
1. 安装 commitlint
2. 配置中文提交模板
3. 添加 husky 钩子
...
```

**提交格式**：
```
feat(用户): 添加用户注册功能
fix(订单): 修复订单状态异常
docs(文档): 更新 README
```

---

### /chinese-git-workflow - 中文 Git 工作流
**使用场景**：配置国内 Git 平台

**示例**：
```
用户：配置 Gitee 的 SSH

AI：/chinese-git-workflow
让我配置 Gitee：
1. 生成 SSH 密钥
2. 添加到 Gitee
3. 配置 Git 缓存
...
```

---

## 📝 实用技巧

### 快速开发流程

**简单功能**：
```
/tdd → 实现 → /verification-before-completion
```

**复杂功能**：
```
/brainstorming → /writing-plans → /tdd → 实现 → /verification-before-completion
```

**紧急修复**：
```
/diagnose → /systematic-debugging → /verification-before-completion
```

### 团队协作流程

**需求评审**：
```
/brainstorming → /grill-me → /writing-plans
```

**代码审查**：
```
/requesting-code-review → /receiving-code-review → /chinese-code-review
```

**发布准备**：
```
/verification-before-completion → /finishing-a-development-branch
```

### 质量保证流程

**每个功能**：
```
/tdd → 实现 → /verification-before-completion
```

**每个修复**：
```
/diagnose → /systematic-debugging → /verification-before-completion
```

**每个 PR**：
```
/requesting-code-review → /verification-before-completion → /finishing-a-development-branch
```

---

## 💡 使用原则

1. **设计先于编码** - 任何功能先用 `/brainstorming` 探索
2. **测试先于实现** - 用 `/tdd` 或 `/test-driven-development`
3. **验证先于完成** - 用 `/verification-before-completion`
4. **1% 法则** - 只要有 1% 的可能性匹配，就先调用 skill 检查

---

## 🎯 场景速查表

| 场景 | 推荐 Skills |
|------|------------|
| 新功能设计 | /brainstorming → /grill-me → /writing-plans |
| 实现功能 | /tdd → 实现 → /verification-before-completion |
| 调试问题 | /diagnose → /systematic-debugging |
| 代码审查 | /requesting-code-review → /chinese-code-review |
| 发布上线 | /verification-before-completion → /finishing-a-development-branch |
| 快速原型 | /prototype → /verification-before-completion |
| 架构重构 | /zoom-out → /improve-codebase-architecture |
| 团队协作 | /dispatching-parallel-agents → /subagent-driven-development |
| 文档编写 | /chinese-documentation → /to-prd |
| 项目管理 | /to-issues → /triage |

---

**最后更新**: 2026-05-23

# Superpowers-ZH 中文增强版

本项目已安装 superpowers-zh + mattpocock/skills + agency-agents-zh 技能框架。

## 核心规则

1. **收到任务时，先检查是否有匹配的 skill** — 哪怕只有 1% 的可能性也要检查
2. **设计先于编码** — 收到功能需求时，先用 brainstorming skill 做需求分析
3. **测试先于实现** — 写代码前先写测试（TDD）
4. **验证先于完成** — 声称完成前必须运行验证命令

## 可用 Skills

Skills 位于 `.claude/skills/` 目录，每个 skill 有独立的 `SKILL.md` 文件。

### 方法论 Skills (superpowers-zh)
- **brainstorming**: 头脑风暴，将想法转化为设计
- **chinese-code-review**: 中文代码审查
- **chinese-commit-conventions**: 中文提交规范
- **chinese-documentation**: 中文文档编写
- **chinese-git-workflow**: 中文 Git 工作流
- **dispatching-parallel-agents**: 并行代理调度
- **executing-plans**: 执行计划
- **finishing-a-development-branch**: 完成开发分支
- **mcp-builder**: MCP 构建器
- **receiving-code-review**: 接收代码审查
- **requesting-code-review**: 请求代码审查
- **subagent-driven-development**: 子代理驱动开发
- **systematic-debugging**: 系统调试
- **test-driven-development**: 测试驱动开发
- **using-git-worktrees**: 使用 Git 工作树
- **using-superpowers**: 使用 superpowers
- **verification-before-completion**: 完成前验证
- **workflow-runner**: 工作流运行器
- **writing-plans**: 编写计划
- **writing-skills**: 编写技能

### 工程技能 (mattpocock/skills)
- **diagnose**: 诊断问题
- **grill-me**: 严格审查计划或设计
- **grill-with-docs**: 带文档的严格审查
- **improve-codebase-architecture**: 改进代码架构
- **prototype**: 原型开发
- **setup-matt-pocock-skills**: 设置 Matt Pocock 技能
- **tdd**: 测试驱动开发
- **to-issues**: 转换为问题
- **to-prd**: 转换为产品需求文档
- **triage**: 分类处理
- **zoom-out**: 全局视角

### 生产力技能
- **grill-me**: 严格审查计划或设计
- **context**: 上下文管理

## 如何使用

当任务匹配某个 skill 时，使用 `Skill` 工具加载对应 skill 并严格遵循其流程。绝不要用 Read 工具读取 SKILL.md 文件。

如果你认为哪怕只有 1% 的可能性某个 skill 适用于你正在做的事情，你必须调用该 skill 检查。

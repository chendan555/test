# Agency-Agents-ZH 使用指南

> 本文档详细介绍了 104 个 AI 专家角色的分类、使用场景和调用方法。

---

## 📋 概述

Agency-Agents-ZH 提供了 **104 个即插即用的 AI 专家角色**，涵盖工程、设计、项目管理、测试等多个领域。

### 文件位置
- **全局安装**: `~/.claude/agents/`
- **项目级**: `.claude/agents/`（可选）

### 文件格式
每个 agent 是一个 Markdown 文件，包含：
```yaml
---
name: Agent 名称
description: 角色描述
emoji: 🎯
color: blue
---
```

---

## 🏢 部门分类

### 🔧 工程部门 (Engineering) - 38 个

#### 架构师类
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `engineering-backend-architect` | 后端架构师 | 设计微服务、数据库架构、API 设计 |
| `engineering-frontend-developer` | 前端开发者 | React/Vue/Angular 开发、UI 实现 |
| `engineering-software-architect` | 软件架构师 | 系统设计、技术选型、架构评审 |
| `engineering-devops-automator` | DevOps 自动化 | CI/CD、基础设施自动化、云运维 |

#### 开发者类
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `engineering-ai-engineer` | AI 工程师 | 机器学习模型开发、AI 系统部署 |
| `engineering-data-engineer` | 数据工程师 | 数据管道、ETL、数据仓库 |
| `engineering-mobile-developer` | 移动应用开发者 | iOS/Android 开发、跨平台应用 |
| `engineering-embedded-firmware-engineer` | 嵌入式固件工程师 | ESP32、STM32、RTOS 固件开发 |

#### 测试类
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `engineering-embedded-qa-engineer` | 嵌入式测试工程师 | 硬件在环测试、固件自动化测试 |
| `engineering-api-tester` | API 测试员 | API 验证、性能测试、质量保证 |

---

### 🎨 设计部门 (Design) - 7 个

| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `design-ui-designer` | UI 设计师 | 视觉设计系统、组件库、像素级界面 |
| `design-ux-architect` | UX 架构师 | 技术架构与 UX 结合、CSS 体系 |
| `design-ux-researcher` | UX 研究员 | 用户行为分析、可用性测试 |
| `design-brand-guardian` | 品牌守护者 | 品牌形象开发、一致性维护 |
| `design-image-prompt-engineer` | 图像提示词工程师 | AI 图像生成、摄影美学 |
| `design-inclusive-visuals-specialist` | 包容性视觉专家 | 消除 AI 图像偏见、文化多样性 |
| `design-visual-storyteller` | 视觉叙事师 | 多媒体内容、品牌叙事 |

---

### 📋 项目管理部门 (Project Management) - 6 个

| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `project-management-project-shepherd` | 项目牧羊人 | 跨部门协调、时间线管理、利益方对齐 |
| `project-management-studio-producer` | 工作室制片人 | 战略领导、资源分配、多项目管理 |
| `project-management-studio-operations` | 工作室运营 | 日常效率、流程优化、资源协调 |
| `project-management-jira-workflow-steward` | Jira 工作流管家 | Jira 工作流、Git 集成、分支策略 |
| `project-management-experiment-tracker` | 实验追踪员 | A/B 测试、功能实验、数据驱动决策 |
| `project-manager-senior` | 高级项目经理 | 规格说明拆解、范围控制、需求还原 |

---

### 🧪 测试部门 (Testing) - 7 个

| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `testing-api-tester` | API 测试员 | API 验证、性能测试、安全测试 |
| `testing-accessibility-auditor` | 无障碍审核员 | WCAG 标准、屏幕阅读器测试 |
| `testing-evidence-collector` | 证据收集者 | 测试证据链完整性、质量报告 |
| `testing-embedded-qa-engineer` | 嵌入式测试工程师 | HIL 测试、固件自动化、EMC 测试 |
| `testing-model-qa-expert` | 模型 QA 专家 | ML 模型审计、校准测试、可解释性分析 |
| `testing-reality-checker` | 现实检验者 | 基于证据的认证、生产就绪评估 |
| `testing-test-result-analyst` | 测试结果分析师 | 测试评估、质量度量、数据洞察 |

---

### 🎯 专项领域 (Specialized) - 46 个

#### AI/ML 领域
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `specialized-ai-engineer` | AI 工程师 | 模型开发、AI 系统部署 |
| `specialized-ai-data-remediation-engineer` | AI 数据修复工程师 | 数据异常检测、自动修复 |
| `specialized-prompt-engineer` | 提示词工程师 | LLM 提示词设计、优化 |
| `specialized-ai-governance-policy-expert` | AI 治理政策专家 | AI 合规、伦理审查 |

#### 安全领域
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `specialized-security-engineer` | 安全工程师 | 威胁建模、漏洞评估、安全审查 |
| `specialized-threat-detection-engineer` | 威胁检测工程师 | SIEM 规则、威胁狩猎 |
| `specialized-blockchain-security-auditor` | 区块链安全审计师 | 智能合约漏洞检测、形式化验证 |

#### 医疗健康
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `specialized-healthcare-marketing-compliance` | 医疗健康营销合规师 | 医疗广告合规、隐私保护 |
| `specialized-healthcare-customer-service` | 医疗客服专家 | 患者支持、账单查询、预约管理 |

#### 法律合规
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `specialized-legal-document-reviewer` | 法律文书审查专家 | 合同审查、风险条款标记 |
| `specialized-compliance-auditor` | 合规审计师 | SOC 2、ISO 27001、HIPAA 审计 |

#### 金融财务
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `specialized-accounts-payable-agent` | 应付账款智能体 | 供应商付款、发票处理 |
| `specialized-credit-manager-assistant` | 信贷经理助手 | 借款人接待、资格预审 |

#### 电商零售
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `specialized-dynamic-pricing-strategist` | 动态定价策略师 | 电商定价、促销策略 |
| `specialized-retail-returns-expert` | 零售退货专家 | 退货换货、防欺诈 |

#### 人力资源
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `specialized-recruitment-expert` | 招聘专家 | 人才获取、筛选评估 |
| `specialized-hr-onboarding-specialist` | HR 入职管理专家 | 员工迎新、文档管理 |

#### 房地产
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `specialized-real-estate-agent-assistant` | 房地产经纪助手 | 买方代理、卖方代理、房源管理 |

#### 酒店服务
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `specialized-hotel-guest-service-expert` | 酒店宾客服务专家 | 预订管理、礼宾服务、宾客投诉 |

#### 语言翻译
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `specialized-technical-translator` | 技术翻译专家 | 编程、AI、云计算术语翻译 |
| `specialized-technical-documentation-engineer` | 技术文档工程师 | API 参考、README、教程 |

#### 开发者关系
| Agent | 描述 | 使用场景 |
|-------|------|---------|
| `specialized-developer-evangelist` | 开发者布道师 | 开发者社区、技术内容、DX 优化 |

---

## 🎯 如何使用 Agents

### 方法 1: 通过 Agent 工具调用

在 Claude Code 中，可以通过 `Agent` 工具调用特定的 agent：

```
用户：帮我设计一个微服务架构

AI：[调用 engineering-backend-architect agent]
让我以后端架构师的视角来设计这个架构...
```

### 方法 2: 在 CLAUDE.md 中注册

在项目的 `CLAUDE.md` 中列出可用的 agents：

```markdown
## 可用 Agents

### 工程部门
- **后端架构师**: 用于系统设计、数据库架构
- **前端开发者**: 用于 UI 实现、React/Vue 开发
- **DevOps 自动化**: 用于 CI/CD、基础设施

### 设计部门
- **UI 设计师**: 用于视觉设计、组件库
- **UX 架构师**: 用于技术架构与 UX 结合
```

### 方法 3: 通过 Skill 调用

某些 skills 会自动调用相关的 agent：

```
用户：/brainstorming
我想设计一个电商系统

AI：[自动调用相关 agents]
- 后端架构师：设计系统架构
- UI 设计师：设计用户界面
- 数据工程师：设计数据模型
```

---

## 💡 实际业务场景

### 场景 1: 电商系统开发

```
用户：我们需要开发一个电商系统

AI：[调用多个 agents 协作]

项目牧羊人：
- 制定项目计划
- 协调各团队资源
- 管理项目风险

后端架构师：
- 设计微服务架构
- 设计数据库 schema
- 设计 API 接口

UI 设计师：
- 设计用户界面
- 创建设计系统
- 制作交互原型

数据工程师：
- 设计数据管道
- 构建数据仓库
- 实现 ETL 流程

测试工程师：
- 制定测试策略
- 编写测试用例
- 执行自动化测试
```

### 场景 2: 医疗健康系统

```
用户：需要开发一个电子病历系统

AI：[调用专业 agents]

医疗健康营销合规师：
- 确保符合 HIPAA 要求
- 设计数据隐私保护
- 制定合规策略

后端架构师：
- 设计安全的数据存储
- 实现访问控制
- 构建审计日志

安全工程师：
- 进行威胁建模
- 评估安全风险
- 设计安全措施

API 测试员：
- 测试 API 安全性
- 验证数据加密
- 检查访问控制
```

### 场景 3: 金融支付系统

```
用户：需要实现支付网关对接

AI：[调用专业 agents]

合规审计师：
- 确保符合 PCI-DSS
- 设计安全措施
- 制定审计策略

后端架构师：
- 设计支付流程
- 实现幂等性
- 构建对账系统

API 测试员：
- 测试支付接口
- 验证签名机制
- 检查异常处理

安全工程师：
- 评估安全风险
- 设计加密方案
- 实现 fraud 检测
```

### 场景 4: 移动应用开发

```
用户：需要开发一个社交应用

AI：[调用相关 agents]

移动应用开发者：
- 设计应用架构
- 实现核心功能
- 优化性能体验

UI 设计师：
- 设计用户界面
- 创建交互原型
- 制定设计规范

UX 研究员：
- 分析用户需求
- 进行可用性测试
- 提供设计建议

测试工程师：
- 编写自动化测试
- 执行性能测试
- 检查兼容性
```

---

## 🔧 Agent 调用示例

### 示例 1: 调用后端架构师

```
用户：帮我设计一个用户认证系统

AI：[调用 Agent tool]
{
  "subagent_type": "engineering-backend-architect",
  "prompt": "设计一个安全的用户认证系统，支持 OAuth2 + JWT，需要考虑扩展性和安全性"
}

后端架构师：
好的，让我设计这个认证系统：

1. **架构设计**
   - 采用 OAuth2 + JWT 方案
   - 支持多种认证方式
   - 实现 Token 刷新机制

2. **数据库设计**
   - 用户表：存储用户基本信息
   - Token 表：存储访问令牌
   - 审计日志：记录登录行为

3. **安全措施**
   - 密码加密存储
   - Token 过期策略
   - 异常登录检测
...
```

### 示例 2: 调用 UI 设计师

```
用户：帮我设计一个仪表盘界面

AI：[调用 Agent tool]
{
  "subagent_type": "design-ui-designer",
  "prompt": "设计一个数据分析仪表盘，需要展示关键指标、图表和实时数据"
}

UI 设计师：
好的，让我设计这个仪表盘：

1. **布局设计**
   - 顶部：关键指标卡片
   - 中部：图表区域
   - 底部：详细数据表格

2. **视觉设计**
   - 使用深色主题
   - 主色调：蓝色系
   - 强调色：绿色（增长）、红色（下降）

3. **交互设计**
   - 图表支持缩放
   - 数据支持筛选
   - 支持时间范围选择
...
```

### 示例 3: 调用项目牧羊人

```
用户：这个项目需要协调多个团队

AI：[调用 Agent tool]
{
  "subagent_type": "project-management-project-shepherd",
  "prompt": "协调前端、后端、测试三个团队，完成电商系统的开发"
}

项目牧羊人：
好的，让我制定协调计划：

1. **团队分工**
   - 前端团队：用户界面开发
   - 后端团队：API 和数据库
   - 测试团队：质量保证

2. **时间线规划**
   - 第 1-2 周：需求分析和设计
   - 第 3-6 周：并行开发
   - 第 7 周：集成测试
   - 第 8 周：上线部署

3. **沟通机制**
   - 每日站会：同步进度
   - 周报：汇报状态
   - 里程碑：评审验收
...
```

---

## 📊 Agents 数量统计

| 部门 | 数量 | 主要职责 |
|------|------|---------|
| 工程部门 | 38 | 架构设计、开发实现、DevOps |
| 设计部门 | 7 | UI/UX 设计、品牌维护 |
| 项目管理 | 6 | 项目协调、流程管理 |
| 测试部门 | 7 | 质量保证、测试验证 |
| 专项领域 | 46 | 医疗、金融、法律等专业领域 |
| **总计** | **104** | - |

---

## 💡 使用原则

1. **专业对口** - 根据任务类型选择对应的 agent
2. **团队协作** - 复杂任务可调用多个 agents 协作
3. **专业深度** - 专业领域选择专项 agent
4. **灵活组合** - 根据项目需求组合不同 agent

---

## 🎯 场景速查表

| 场景 | 推荐 Agents |
|------|------------|
| 系统架构设计 | 后端架构师 + 软件架构师 |
| 用户界面开发 | UI 设计师 + 前端开发者 |
| 数据库设计 | 后端架构师 + 数据工程师 |
| API 开发 | 后端架构师 + API 测试员 |
| 移动应用开发 | 移动应用开发者 + UI 设计师 |
| 安全审计 | 安全工程师 + 合规审计师 |
| 项目管理 | 项目牧羊人 + Jira 工作流管家 |
| 医疗系统 | 医疗合规师 + 后端架构师 |
| 金融系统 | 合规审计师 + 安全工程师 |
| 电商系统 | 后端架构师 + UI 设计师 + 测试工程师 |

---

**最后更新**: 2026-05-23

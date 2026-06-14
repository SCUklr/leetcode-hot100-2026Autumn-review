# AI Coding 题 SOP

下面给你一个**可复用的标准操作流程（SOP）**，分为 5 个阶段，每个阶段都有具体的提示词模板。

---

## 一、前期准备：上下文注入（Context Injection）

**目标**：让 AI 拥有和你一样的信息密度，避免它"瞎猜"。

### 提示词模板

```markdown
# 角色设定
你是一位资深全栈开发工程师，擅长 Spring Boot + React 技术栈，代码风格遵循阿里巴巴 Java 开发手册，注重可维护性和边界 case 处理。

# 项目上下文
【粘贴题目给的 README / 需求文档全文】

# 技术约束
- 后端：Spring Boot 3.x + Java 17 + MyBatis-Plus + MySQL 8.0
- 前端：React 18 + TypeScript + Ant Design 5.x
- 其他要求：【如需要单元测试覆盖率 > 80%、接口响应时间 < 200ms 等】

# 当前任务
请基于以上信息，帮我完成以下工作。我们分阶段进行，当前先进行第一阶段。
```

> **为什么先给角色？** 这相当于给 AI 一个"人格面具"，让它在后续所有回答中都保持一致的决策风格（比如优先选哪种设计模式、异常怎么处理）。

---

## 二、第一阶段：需求澄清与方案设计（Design Phase）

**目标**：暴露隐藏需求，确定技术方案，避免后期返工。

### 提示词模板

```markdown
## Phase 1：需求分析与方案设计

在写代码之前，请先完成以下交付物：

1. **需求澄清清单**：列出文档中模糊或缺失的点（如并发量假设、数据量级、幂等性要求），并给出你的合理假设。
2. **领域模型设计**：画出核心实体关系（可用文本表格或 Mermaid 类图），标注主键、索引、外键关系。
3. **接口契约**：列出所有需要实现的 REST API（方法、路径、请求/响应 DTO、状态码）。
4. **技术方案选型说明**：为什么选择某方案（如缓存用 Redis 而非本地缓存？分库分表是否必要？）。
5. **风险点与兜底策略**：列出 3 个最可能出问题的点及你的防御措施。

请用中文回答，技术术语保留英文。
```

> **笔试加分点**：面试官想看的是你"有没有工程思维"，不是直接堆代码。这个阶段能体现你识别边界 case 的能力。

---

## 三、第二阶段：生成源码（Implementation Phase）

**目标**：让 AI 按你确认的方案，分模块生成可运行代码。

### 提示词模板

```markdown
## Phase 2：代码实现

基于 Phase 1 确认的方案，请按以下规范生成代码：

### 代码规范
- 遵循 DDD 四层架构：interface / application / domain / infrastructure
- 所有 DTO 使用 Java Record，字段添加 @NotNull / @Size 等校验注解
- 数据库操作统一用 MyBatis-Plus，复杂查询手写 XML
- 异常处理：业务异常抛 BusinessException，统一由 GlobalExceptionHandler 捕获
- 日志：关键入口用 @Slf4j 打印入参，敏感字段脱敏

### 输出格式
每个文件请用以下格式输出：

```java
// File: src/main/java/com/example/domain/entity/User.java
package com.example.domain.entity;

// ... 完整代码

请按以下优先级依次实现：

1. 数据库表结构（DDL）
2. Domain 层（Entity、Value Object、Repository 接口）
3. Infrastructure 层（Mapper、Repository 实现）
4. Application 层（Service、DTO、Command/Query）
5. Interface 层（Controller、VO、参数校验）
6. 配置文件（application.yml、MyBatis 配置）

每完成一层，告诉我"第 X 层已完成"，我确认后再继续下一层。
```

> **关键技巧**：要求 AI 用 `// File: ...` 的格式输出，方便你直接复制粘贴到项目里，或者让 AI 后续打包成 zip。

---



## 四、第三阶段：测试与边界加固（Testing Phase）

**目标**：生成单元测试、集成测试，并覆盖边界 case。

### 提示词模板

```markdown
## Phase 3：测试与边界验证

请为 Phase 2 生成的代码补充以下测试：

1. **单元测试**（JUnit 5 + Mockito）：
   - 每个 Service 方法的正常路径 + 异常路径
   - 边界 case：空集合、超长字符串、并发修改冲突
   - 使用 @ParameterizedTest 覆盖多组输入

2. **集成测试**（Spring Boot Test + Testcontainers）：
   - 启动真实 MySQL 容器，验证端到端流程
   - 测试事务回滚场景

3. **代码覆盖率报告**：
   - 说明当前测试覆盖了哪些分支，哪些还没覆盖

4. **手动测试清单**：
   - 列出 5 个需要 Postman / curl 手动验证的场景（如重复提交、越权访问）

请同样用 `// File: ...` 格式输出测试代码。
```

---

## 五、第四阶段：文档与交付（Documentation Phase）

**目标**：输出 README、API 文档、部署说明，体现"可交接"意识。

### 提示词模板

```markdown
## Phase 4：项目文档

请生成以下文档：

1. **README.md**：
   - 项目简介、技术栈、快速启动命令（docker-compose up）
   - 目录结构说明
   - 核心设计决策（为什么这样设计）

2. **API 文档**（Markdown 表格）：
   - 所有接口的 curl 示例

3. **CHANGELOG.md**：
   - 按 Phase 1→4 记录每个阶段的决策和妥协

4. **待办清单（TODO）**：
   - 如果时间不够，哪些功能可以降级或后续迭代
```

---

## 六、第五阶段：迭代优化（Iteration Phase）

**目标**：针对 AI 生成的代码进行定向修复。

### 常见修复提示词

```markdown
# 场景 1：发现性能问题
"Phase 2 生成的 OrderService.getList() 用了 SELECT *，请改为分页查询 + 指定字段，并解释为什么原方案在 10w 数据量下会慢。"

# 场景 2：发现安全漏洞
"UserController 的 updateProfile 接口没有校验用户只能改自己的数据，请补充 @PreAuthorize 或手动鉴权逻辑。"

# 场景 3：代码风格不一致
"请将所有返回 Result<T> 的地方统一用 Result.success() / Result.error() 构造，不要直接 new Result<>()。"

# 场景 4：补充设计模式
"当前 OrderService 直接依赖 PaymentClient，请改为策略模式 + 工厂模式，支持支付宝/微信/银联三种支付渠道的扩展。"
```

---

## 七、给你的 3 个核心建议

| 建议                                | 说明                                                         |
| ----------------------------------- | ------------------------------------------------------------ |
| **1. 不要一次性让 AI 生成全部代码** | 分阶段确认，每阶段输出后你快速 review，有问题立即纠正。一次性生成 1000 行代码，bug 率极高。 |
| **2. 主动暴露你的决策过程**         | 在提示词里写"我选择 Redis 缓存是因为..."，这样面试官能看到你的技术判断力，而不只是 AI 的输出。 |
| **3. 保留"人工干预点"**             | 在关键位置（如金额计算、权限校验）要求 AI 加注释 `// TODO: 人工复核 - 涉及资金安全`，体现你的风险意识。 |

---

## 八、快速启动模板（一键复制版）

如果你时间紧张，可以直接用这个**极简版 SOP**：

```markdown
你是一位资深 Java 后端工程师。请按以下步骤帮我完成一个【XXX系统】的开发，每完成一步等我确认后再继续：

Step 1 - 设计：分析需求，输出 ER 图 + API 列表 + 技术方案（含 3 个风险点）
Step 2 - 代码：按 DDD 四层架构生成完整源码，使用 Spring Boot 3 + MyBatis-Plus + MySQL
Step 3 - 测试：生成 JUnit 单元测试和集成测试，覆盖正常/异常/边界路径
Step 4 - 文档：输出 README + API curl 示例 + 本地启动命令

代码规范：
- Java 17 + Record DTO + 校验注解
- 统一异常处理 + SLF4J 日志
- 所有文件用 // File: 路径 的格式输出
```

---

如果你愿意，可以**把一道具体的 AI coding 笔试题发给我**，我直接按这个 SOP 给你演示一遍完整的提示词交互过程，包括每个阶段 AI 应该输出什么、你怎么 review。这样更直观。
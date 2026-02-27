# CC-Projects 项目集成工作区

## 工作区规则

---

## 一、代码风格规范

### 1.1 命名约定
| 类型 | 规范 | 示例 |
|------|------|------|
| 变量/函数 | camelCase | `getUserInfo`, `isLoading` |
| 常量 | UPPER_SNAKE_CASE | `MAX_RETRY_COUNT` |
| 类/接口/类型 | PascalCase | `UserService`, `IUserProps` |
| 文件名 | kebab-case | `user-service.ts` |
| 组件名 | PascalCase | `UserProfile.tsx` |
| 私有属性 | _前缀 | `_privateMethod` |

### 1.2 代码格式化
- **缩进**：2 空格（统一配置 EditorConfig）
- **引号**：优先使用单引号
- **分号**：不强制，保持项目统一
- **行宽**：最大 100 字符
- **尾逗号**：ESLint/Prettier 自动处理

### 1.3 注释规范
```typescript
/**
 * 函数说明 - 描述功能而非实现
 * @param userId - 用户ID
 * @returns 用户信息对象
 */
function getUser(userId: string): UserInfo {
  // 单行注释：解释复杂逻辑
}
```

### 1.4 代码质量原则
- **DRY原则**：不要重复代码，提取公共逻辑
- **单一职责**：每个函数/类只做一件事
- **命名即文档**：变量名应自解释
- **避免魔法数字**：使用有意义的常量

---

## 二、Git 工作流规范

### 2.1 分支策略
```
main (生产分支)
  └── develop (开发分支)
        ├── feature/xxx (功能分支)
        ├── fix/xxx (修复分支)
        ├── refactor/xxx (重构分支)
        └── docs/xxx (文档分支)
```

### 2.2 提交信息规范（Conventional Commits）
```
<type>(<scope>): <subject>

<body>

<footer>
```

**提交类型**：
| 类型 | 说明 | 示例 |
|------|------|------|
| `feat` | 新功能 | `feat(auth): 添加密码重置功能` |
| `fix` | Bug修复 | `fix(api): 修复用户登录失败问题` |
| `docs` | 文档变更 | `docs: 更新README安装说明` |
| `style` | 代码格式 | `style: 格式化代码缩进` |
| `refactor` | 重构 | `refactor(utils): 重构日期处理函数` |
| `perf` | 性能优化 | `perf: 优化列表渲染性能` |
| `test` | 测试 | `test: 添加用户模块单元测试` |
| `chore` | 构建/工具 | `chore: 更新依赖版本` |
| `ci` | CI配置 | `ci: 添加GitHub Actions配置` |

**提交原则**：
- 标题不超过 50 字符
- 使用祈使句
- 正文每行不超过 72 字符
- 关联 Issue：`Closes #123`

### 2.3 Pull Request 规范
- **PR 标题**：遵循提交信息格式
- **PR 描述**：包含变更说明、测试方法、截图
- **代码审查**：至少 1 人 approve
- **PR 粒度**：单个 PR 不超过 400 行代码

---

## 三、通用开发规范

### 3.1 开发流程
1. **需求分析** → 理解需求，确认技术方案
2. **设计文档** → 在 `docs/` 记录设计方案
3. **功能开发** → 创建分支，编写代码
4. **单元测试** → 编写测试用例，覆盖率 > 80%
5. **代码审查** → 提交 PR，等待审查
6. **合并部署** → 通过审查后合并

### 3.2 测试规范
- **单元测试**：每个函数/模块必须有测试
- **集成测试**：API 接口必须有测试
- **测试命名**：`should_xxx_when_xxx`
- **Bug转测试**：每个 Bug 修复需添加对应测试

### 3.3 文档规范
- 每个项目必须有 `README.md`
- API 文档使用 OpenAPI/Swagger
- 设计文档放在 `docs/` 目录
- 代码即文档：通过命名和注释自解释

### 3.4 安全规范
- 敏感信息禁止提交（使用 `.env` + `.gitignore`）
- SQL 查询使用参数化，防止注入
- 用户输入必须校验和过滤
- 依赖定期更新，检查安全漏洞

---

## 四、技术栈特定规范

### 4.1 TypeScript/JavaScript
```json
// 推荐配置
{
  "strict": true,
  "noImplicitAny": true,
  "strictNullChecks": true
}
```
- 优先使用 `interface` 定义类型
- 避免使用 `any`，必要时用 `unknown`
- 使用 ES6+ 语法特性

### 4.2 React 组件规范
```tsx
// 组件结构顺序
interface Props { }        // 1. 类型定义
const Component: React.FC<Props> = ({ }) => {
  // 2. Hooks
  // 3. 事件处理
  // 4. 渲染逻辑
  return ( )
}
export default Component   // 5. 导出
```

### 4.3 Python 规范
- 遵循 PEP 8 编码规范
- 使用 Type Hints 类型注解
- 使用虚拟环境管理依赖
- 文档字符串使用 Google 风格

### 4.4 API 设计规范
- RESTful 风格
- URL 使用 kebab-case
- 版本控制：`/api/v1/users`
- 统一响应格式：
```json
{
  "code": 0,
  "message": "success",
  "data": { }
}
```

---

## 五、目录结构

```
CC-Projects/
├── CLAUDE.md          # 工作区规则（本文件）
├── frontend/          # 前端项目
│   ├── src/
│   │   ├── components/   # 组件
│   │   ├── hooks/        # 自定义 Hooks
│   │   ├── services/     # API 服务
│   │   ├── utils/        # 工具函数
│   │   └── types/        # 类型定义
│   └── tests/            # 测试文件
├── backend/           # 后端项目
│   ├── src/
│   │   ├── controllers/  # 控制器
│   │   ├── services/     # 业务逻辑
│   │   ├── models/       # 数据模型
│   │   ├── routes/       # 路由
│   │   └── utils/        # 工具函数
│   └── tests/            # 测试文件
├── shared/            # 共享代码/类型定义
└── docs/              # 项目文档
```

---

## 六、技术偏好

- **语言**：TypeScript > JavaScript
- **包管理器**：pnpm > yarn > npm
- **测试框架**：Vitest / Jest
- **代码风格**：ESLint + Prettier
- **Git Hook**：Husky + lint-staged

---

## 七、依赖管理

- **所有依赖必须在当前项目文件夹内安装**
- Python 项目使用虚拟环境（venv）
- Node.js 项目使用 node_modules 本地安装
- **禁止全局安装依赖**

---

## 参考资料

- [Conventional Commits](https://www.conventionalcommits.org/)
- [软件开发最佳实践](https://www.cnblogs.com/liuyajun2022/articles/17473208.html)
- [Git 工作流最佳实践](https://www.atlassian.com/git/tutorials/comparing-workflows)

---

> 此文件为 Claude Code 提供持久的项目指导规则

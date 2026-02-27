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

## 五、前端开发规范

### 5.1 HTML 规范

**文档结构**：
```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>页面标题</title>
</head>
<body>
  <!-- 语义化标签 -->
  <header></header>
  <nav></nav>
  <main>
    <article></article>
    <aside></aside>
  </main>
  <footer></footer>
</body>
</html>
```

**规范要点**：
- 使用语义化标签（`header`, `nav`, `main`, `article`, `section`, `aside`, `footer`）
- 属性使用双引号
- Boolean 属性不赋值：`<input disabled>`
- 图片必须加 `alt` 属性
- 表单元素关联 `label`

---

### 5.2 CSS 规范

**BEM 命名规范**：
```css
/* Block（块） */
.card { }

/* Element（元素） */
.card__header { }
.card__body { }
.card__footer { }

/* Modifier（修饰符） */
.card--featured { }
.card__button--primary { }
```

**CSS 组织顺序**：
```css
.component {
  /* 1. 布局定位 */
  position: absolute;
  display: flex;

  /* 2. 盒模型 */
  width: 100px;
  padding: 10px;
  margin: 10px;

  /* 3. 视觉样式 */
  background: #fff;
  border: 1px solid #ddd;
  color: #333;

  /* 4. 文字排版 */
  font-size: 14px;
  line-height: 1.5;

  /* 5. 动画过渡 */
  transition: all 0.3s;

  /* 6. 其他 */
  cursor: pointer;
}
```

**规范要点**：
- 类名使用小写 + 连字符
- 避免使用 `!important`
- 颜色使用十六进制或 CSS 变量
- 使用 CSS 变量管理主题色
```css
:root {
  --primary-color: #1890ff;
  --text-color: #333;
  --border-radius: 4px;
}
```

---

### 5.3 JavaScript/TypeScript 规范

**变量声明**：
```typescript
// 优先使用 const
const MAX_COUNT = 100;

// 需要重新赋值时使用 let
let currentIndex = 0;

// 禁止使用 var
```

**函数规范**：
```typescript
// ✅ 推荐：箭头函数
const getUserById = (id: string): User => { };

// ✅ 推荐：默认参数
const greet = (name: string = 'Guest'): string => `Hello, ${name}`;

// ✅ 推荐：解构赋值
const { name, age } = user;
```

**异步处理**：
```typescript
// ✅ 推荐：async/await
const fetchData = async () => {
  try {
    const response = await api.get('/users');
    return response.data;
  } catch (error) {
    console.error(error);
    throw error;
  }
};

// ❌ 避免：回调地狱
```

**模块导入**：
```typescript
// ✅ 推荐：按需导入
import { useState, useEffect } from 'react';
import type { User } from './types';

// ❌ 避免：默认导入整个库
import * as _ from 'lodash';
```

---

### 5.4 React 组件规范

**组件结构**：
```tsx
// 1. 导入
import React, { useState, useEffect, useCallback } from 'react';
import type { ChangeEvent } from 'react';

// 2. 类型定义
interface UserCardProps {
  user: User;
  onUpdate?: (user: User) => void;
}

// 3. 组件定义
const UserCard: React.FC<UserCardProps> = ({ user, onUpdate }) => {
  // 3.1 State
  const [isEditing, setIsEditing] = useState(false);

  // 3.2 Hooks
  useEffect(() => {
    // 副作用逻辑
  }, []);

  // 3.3 回调函数
  const handleEdit = useCallback(() => {
    setIsEditing(true);
  }, []);

  // 3.4 事件处理
  const handleChange = (e: ChangeEvent<HTMLInputElement>) => {
    // 处理逻辑
  };

  // 3.5 渲染
  return (
    <div className="user-card">
      {/* JSX */}
    </div>
  );
};

// 4. 导出
export default UserCard;
```

**Hooks 使用规范**：
```tsx
// ✅ 组件顶层调用
const [state, setState] = useState(initialValue);

// ✅ 依赖数组完整
useEffect(() => {
  fetchData(id);
}, [id]);

// ✅ useCallback 缓存函数
const handleClick = useCallback(() => {
  doSomething(dep);
}, [dep]);

// ❌ 条件中调用 Hooks
if (condition) {
  const [state] = useState(); // 错误！
}
```

**条件渲染**：
```tsx
// ✅ 推荐：短路运算
{isLoading && <Spinner />}
{user && <UserProfile user={user} />}

// ✅ 推荐：三元表达式
{isLoggedIn ? <Dashboard /> : <Login />}

// ✅ 推荐：枚举映射
const statusMap = {
  loading: <Spinner />,
  success: <Content />,
  error: <ErrorMessage />,
};
```

**列表渲染**：
```tsx
// ✅ 使用唯一且稳定的 key
{items.map((item) => (
  <Item key={item.id} data={item} />
))}

// ❌ 避免使用 index 作为 key
{items.map((item, index) => (
  <Item key={index} data={item} /> // 不推荐
))}
```

---

### 5.5 Vue 组件规范

**组件结构**：
```vue
<template>
  <!-- 模板内容 -->
  <div class="user-card">
    <span>{{ userName }}</span>
  </div>
</template>

<script setup lang="ts">
// 1. 导入
import { ref, computed, onMounted } from 'vue';
import type { PropType } from 'vue';

// 2. Props 定义
const props = defineProps({
  user: {
    type: Object as PropType<User>,
    required: true,
  },
});

// 3. Emits 定义
const emit = defineEmits<{
  (e: 'update', user: User): void;
}>();

// 4. 响应式数据
const isEditing = ref(false);

// 5. 计算属性
const userName = computed(() => props.user.name);

// 6. 方法
const handleEdit = () => {
  isEditing.value = true;
};

// 7. 生命周期
onMounted(() => {
  // 初始化逻辑
});
</script>

<style scoped>
.user-card {
  /* 样式 */
}
</style>
```

**Props 规范**：
```typescript
// ✅ 推荐：类型 + 默认值
defineProps({
  title: {
    type: String,
    required: true,
  },
  size: {
    type: String as PropType<'small' | 'medium' | 'large'>,
    default: 'medium',
  },
});
```

---

### 5.6 组件设计原则

**单一职责原则**：
```tsx
// ✅ 推荐：职责单一
const UserAvatar = ({ src, alt }) => <img src={src} alt={alt} />;
const UserName = ({ name }) => <span>{name}</span>;
const UserCard = ({ user }) => (
  <div>
    <UserAvatar src={user.avatar} alt={user.name} />
    <UserName name={user.name} />
  </div>
);

// ❌ 避免：职责混杂
const UserCard = ({ user }) => {
  // 包含头像、名称、权限、操作等多重职责
};
```

**组件分类**：
| 类型 | 说明 | 示例 |
|------|------|------|
| 基础组件 | UI 原子组件 | Button, Input, Icon |
| 复合组件 | 基础组件组合 | Form, Table, Modal |
| 业务组件 | 包含业务逻辑 | UserCard, OrderList |
| 页面组件 | 完整页面 | HomePage, UserPage |

**组件质量检验**：
- [ ] 能否不修改代码直接复用到其他项目？
- [ ] 其他人能否仅看文档就正确使用？
- [ ] 修改内部逻辑是否不影响外部使用？
- [ ] Props/API 是否清晰明确？

---

### 5.7 性能优化规范

**React 优化**：
```tsx
// 使用 React.memo 避免不必要的渲染
const MemoComponent = React.memo(Component);

// 使用 useMemo 缓存计算结果
const sortedList = useMemo(() => {
  return list.sort((a, b) => a.name.localeCompare(b.name));
}, [list]);

// 使用 useCallback 缓存回调
const handleClick = useCallback((id) => {
  onSelect(id);
}, [onSelect]);

// 虚拟列表处理大数据
import { FixedSizeList } from 'react-window';
```

**Vue 优化**：
```vue
<script setup>
// 使用 computed 缓存计算
const filteredList = computed(() =>
  list.value.filter(item => item.active)
);

// 使用 shallowRef 减少响应式开销
const bigData = shallowRef(largeArray);

// v-once 静态内容
</script>

<template>
  <div v-once>{{ staticContent }}</div>
</template>
```

---

## 六、UI 美化规范

### 6.1 色彩规范

**三色原则**：
```
主色（60%）+ 辅助色（30%）+ 强调色（10%）
```

**色彩系统定义**：
```css
:root {
  /* 主色 - 品牌色 */
  --primary-50: #e6f4ff;
  --primary-100: #bae0ff;
  --primary-500: #1890ff;  /* 主色调 */
  --primary-700: #0958d9;

  /* 辅助色 - 功能色 */
  --success: #52c41a;
  --warning: #faad14;
  --error: #ff4d4f;
  --info: #1890ff;

  /* 中性色 - 文字/边框/背景 */
  --text-primary: rgba(0, 0, 0, 0.88);
  --text-secondary: rgba(0, 0, 0, 0.65);
  --text-disabled: rgba(0, 0, 0, 0.25);
  --border: #d9d9d9;
  --background: #f5f5f5;
}
```

**色彩使用规范**：
| 用途 | 色彩 | 说明 |
|------|------|------|
| 主要按钮 | primary-500 | 核心操作，最多1个 |
| 次要按钮 | default | 次级操作 |
| 危险操作 | error | 删除、警告等 |
| 成功状态 | success | 完成提示 |
| 禁用状态 | disabled | 不可操作 |

**对比度要求**：
- 正文文字与背景对比度 ≥ 4.5:1
- 大标题与背景对比度 ≥ 3:1
- 使用工具：[WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)

---

### 6.2 间距与布局

**8px 网格系统**：
```css
:root {
  --spacing-xs: 4px;   /* 极小间距 */
  --spacing-sm: 8px;   /* 小间距 */
  --spacing-md: 16px;  /* 中等间距 */
  --spacing-lg: 24px;  /* 大间距 */
  --spacing-xl: 32px;  /* 超大间距 */
  --spacing-2xl: 48px; /* 巨大间距 */
}
```

**常用间距场景**：
| 场景 | 间距 | 示例 |
|------|------|------|
| 图标与文字 | 4-8px | `gap: 8px` |
| 表单字段之间 | 16-24px | `margin-bottom: 16px` |
| 卡片内边距 | 16-24px | `padding: 20px` |
| 模块之间 | 24-32px | `margin-bottom: 32px` |
| 页面边距 | 24-48px | `padding: 24px` |

**布局原则**：
- **对齐**：左对齐为主，居中对齐用于强调
- **留白**：适当留白提升可读性
- **视觉层级**：通过间距区分内容层级

---

### 6.3 字体规范

**字体系统**：
```css
:root {
  /* 字体族 */
  --font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, 'Noto Sans SC', sans-serif;
  --font-mono: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;

  /* 字号 */
  --font-size-xs: 12px;
  --font-size-sm: 14px;
  --font-size-base: 16px;
  --font-size-lg: 18px;
  --font-size-xl: 20px;
  --font-size-2xl: 24px;
  --font-size-3xl: 30px;

  /* 行高 */
  --line-height-tight: 1.25;
  --line-height-base: 1.5;
  --line-height-loose: 1.75;

  /* 字重 */
  --font-weight-normal: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;
  --font-weight-bold: 700;
}
```

**字号使用场景**：
| 元素 | 字号 | 字重 |
|------|------|------|
| 页面大标题 | 24-30px | Bold (700) |
| 模块标题 | 18-20px | Semibold (600) |
| 正文内容 | 14-16px | Normal (400) |
| 辅助说明 | 12px | Normal (400) |
| 按钮文字 | 14px | Medium (500) |

---

### 6.4 阴影与圆角

**阴影层级**：
```css
:root {
  /* 卡片阴影 */
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);
  --shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1);
  --shadow-lg: 0 10px 15px rgba(0, 0, 0, 0.1);
  --shadow-xl: 0 20px 25px rgba(0, 0, 0, 0.15);

  /* 弹窗阴影 */
  --shadow-popup: 0 6px 16px 0 rgba(0, 0, 0, 0.08),
                  0 3px 6px -4px rgba(0, 0, 0, 0.12),
                  0 9px 28px 8px rgba(0, 0, 0, 0.05);
}
```

**圆角规范**：
```css
:root {
  --radius-sm: 4px;   /* 小圆角：标签、徽章 */
  --radius-md: 8px;   /* 中圆角：按钮、输入框 */
  --radius-lg: 12px;  /* 大圆角：卡片 */
  --radius-xl: 16px;  /* 超大圆角：模态框 */
  --radius-full: 9999px; /* 圆形：头像 */
}
```

---

### 6.5 动画与交互

**动画时长**：
```css
:root {
  --duration-fast: 150ms;   /* 快速：hover效果 */
  --duration-base: 300ms;   /* 基础：展开收起 */
  --duration-slow: 500ms;   /* 缓慢：页面过渡 */
}
```

**缓动函数**：
```css
:root {
  --ease-in: cubic-bezier(0.4, 0, 1, 1);
  --ease-out: cubic-bezier(0, 0, 0.2, 1);
  --ease-in-out: cubic-bezier(0.4, 0, 0.2, 1);
  --ease-bounce: cubic-bezier(0.68, -0.55, 0.265, 1.55);
}
```

**常用动画效果**：
```css
/* 淡入淡出 */
.fade-enter { opacity: 0; }
.fade-enter-active { opacity: 1; transition: opacity var(--duration-base); }

/* 滑入滑出 */
.slide-up-enter {
  opacity: 0;
  transform: translateY(20px);
}

/* 按钮悬停 */
.btn:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
  transition: all var(--duration-fast);
}

/* 点击反馈 */
.btn:active {
  transform: scale(0.98);
}

/* 加载动画 */
@keyframes spin {
  to { transform: rotate(360deg); }
}
.spinner {
  animation: spin 1s linear infinite;
}
```

**交互动画原则**：
- ✅ 动画时长控制在 150-500ms
- ✅ 使用 `transform` 和 `opacity`（GPU加速）
- ✅ 提供有意义的视觉反馈
- ❌ 避免过度动画影响性能
- ❌ 避免动画打断用户操作

---

### 6.6 响应式设计

**断点定义**：
```css
:root {
  --breakpoint-xs: 480px;   /* 手机 */
  --breakpoint-sm: 576px;   /* 大手机 */
  --breakpoint-md: 768px;   /* 平板 */
  --breakpoint-lg: 992px;   /* 小桌面 */
  --breakpoint-xl: 1200px;  /* 桌面 */
  --breakpoint-2xl: 1600px; /* 大桌面 */
}
```

**响应式规范**：
```css
/* 移动优先 */
.container {
  padding: 16px;
}

@media (min-width: 768px) {
  .container {
    padding: 24px;
  }
}

@media (min-width: 1200px) {
  .container {
    padding: 32px;
    max-width: 1200px;
    margin: 0 auto;
  }
}
```

**适配要点**：
| 设备 | 布局 | 间距 |
|------|------|------|
| 手机 (<768px) | 单列 | 紧凑 |
| 平板 (768-992px) | 双列 | 适中 |
| 桌面 (>992px) | 多列 | 宽松 |

---

### 6.7 暗色模式

**暗色模式色彩**：
```css
:root {
  --bg-primary: #ffffff;
  --bg-secondary: #f5f5f5;
  --text-primary: rgba(0, 0, 0, 0.88);
}

[data-theme='dark'] {
  --bg-primary: #141414;
  --bg-secondary: #1f1f1f;
  --text-primary: rgba(255, 255, 255, 0.85);
  --border: #424242;
}
```

**暗色模式切换**：
```typescript
// 检测系统偏好
const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;

// 切换主题
const toggleTheme = (isDark: boolean) => {
  document.documentElement.setAttribute(
    'data-theme',
    isDark ? 'dark' : 'light'
  );
};
```

---

### 6.8 常用 UI 组件样式

**按钮**：
```css
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 8px 16px;
  font-size: 14px;
  font-weight: 500;
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: all var(--duration-fast);
}

.btn-primary {
  background: var(--primary-500);
  color: #fff;
  border: none;
}

.btn-primary:hover {
  background: var(--primary-700);
}
```

**卡片**：
```css
.card {
  background: var(--bg-primary);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  padding: 20px;
  border: 1px solid var(--border);
  transition: box-shadow var(--duration-fast);
}

.card:hover {
  box-shadow: var(--shadow-md);
}
```

**输入框**：
```css
.input {
  width: 100%;
  padding: 8px 12px;
  font-size: 14px;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  transition: border-color var(--duration-fast);
}

.input:focus {
  outline: none;
  border-color: var(--primary-500);
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}
```

---

## 七、目录结构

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

## 八、技术偏好

- **语言**：TypeScript > JavaScript
- **包管理器**：pnpm > yarn > npm
- **测试框架**：Vitest / Jest
- **代码风格**：ESLint + Prettier
- **Git Hook**：Husky + lint-staged

---

## 九、依赖管理

- **所有依赖必须在当前项目文件夹内安装**
- Python 项目使用虚拟环境（venv）
- Node.js 项目使用 node_modules 本地安装
- **禁止全局安装依赖**

---

## 参考资料

- [Conventional Commits](https://www.conventionalcommits.org/)
- [软件开发最佳实践](https://www.cnblogs.com/liuyajun2022/articles/17473208.html)
- [Git 工作流最佳实践](https://www.atlassian.com/git/tutorials/comparing-workflows)
- [前端研发规范](https://blog.csdn.net/weixin_45266979/article/details/135483383)
- [React 组件设计最佳实践](https://blog.csdn.net/gitblog_00205/article/details/152773195)
- [HTML+CSS布局规范](https://www.w3cschool.cn/article/7445963.html)
- [UI设计色彩搭配原则](https://blog.csdn.net/2401_82617164/article/details/146471095)
- [CSS动画技巧](https://blog.csdn.net/ByteVein/article/details/153415395)
- [UI动画设计技巧](https://blog.csdn.net/uisms/article/details/151862036)

---

> 此文件为 Claude Code 提供持久的项目指导规则

# Enterprise 模式配置问题排查

## 🔍 问题现象

设置 `AUTH_MODE=enterprise` 后，打开网址仍然需要输入密码账号。

## ✅ 解决方案

### 步骤1：确认配置正确

检查 `.env` 文件：

```bash
# 打开 .env 文件
notepad .env  # Windows
# 或
nano .env      # Linux/macOS
```

确保有以下配置：
```bash
AUTH_MODE=enterprise
```

**注意：**
- 不要有多余的空格
- 不要有引号
- 确保是 `enterprise`（小写）

### 步骤2：完全重启服务器

**重要：必须完全停止并重新启动服务器**

```bash
# 1. 停止服务器
# 按 Ctrl+C 或关闭终端窗口

# 2. 等待几秒钟，确保进程完全退出

# 3. 重新启动
python run_server.py
```

### 步骤3：清除浏览器缓存

**这是关键步骤！** 浏览器可能缓存了旧的认证状态。

**方法1：硬刷新（推荐）**
- **Chrome/Edge**: `Ctrl + Shift + R` 或 `Ctrl + F5`
- **Firefox**: `Ctrl + Shift + R` 或 `Ctrl + F5`
- **Safari**: `Cmd + Shift + R`

**方法2：清除缓存**
1. 按 `Ctrl + Shift + Delete`（Windows）或 `Cmd + Shift + Delete`（Mac）
2. 选择"缓存的图片和文件"
3. 点击"清除数据"

**方法3：使用隐私/无痕模式**
- 打开新的隐私/无痕窗口
- 访问 http://localhost:9527/editor

### 步骤4：检查服务器日志

启动服务器后，查看输出：

```
Enterprise mode: Redirecting / to /editor
```

如果看到这个日志，说明后端配置正确。

### 步骤5：验证配置

访问以下URL检查配置：

```
http://localhost:9527/api/auth/mode
```

应该返回：
```json
{
  "mode": "enterprise"
}
```

## 🐛 常见问题

### Q1: 配置后仍然需要登录？

**检查清单：**
1. ✅ `.env` 文件是否保存？
2. ✅ 服务器是否重启？
3. ✅ 浏览器缓存是否清除？
4. ✅ 是否访问了正确的URL（http://localhost:9527/editor）？

**解决方法：**
```bash
# 1. 确认配置
cat .env | grep AUTH_MODE
# 应该显示: AUTH_MODE=enterprise

# 2. 完全停止服务器（关闭终端窗口）

# 3. 清除浏览器缓存（Ctrl+Shift+Delete）

# 4. 重新启动服务器
python run_server.py

# 5. 使用隐私模式访问
# 或访问: http://localhost:9527/editor
```

### Q2: 访问 /editor 还是跳转到 /auth？

**原因：**
- 前端 JavaScript 可能缓存了旧的认证逻辑
- 浏览器缓存了旧的页面

**解决：**
1. **清除浏览器缓存**（最重要！）
2. **硬刷新页面**（Ctrl+Shift+R）
3. **使用隐私模式**访问

### Q3: 如何确认 Enterprise 模式已生效？

**检查方法：**

1. **检查后端配置**
   ```bash
   # 访问API端点
   curl http://localhost:9527/api/auth/mode
   # 或浏览器访问: http://localhost:9527/api/auth/mode
   ```
   应该返回：`{"mode": "enterprise"}`

2. **检查服务器日志**
   ```
   Enterprise mode: Redirecting / to /editor
   ```

3. **直接访问编辑器**
   ```
   http://localhost:9527/editor
   ```
   应该直接进入编辑器，不跳转到登录页

### Q4: 修改配置后需要做什么？

**必须做的3件事：**
1. ✅ **保存 .env 文件**
2. ✅ **重启服务器**（完全停止后重新启动）
3. ✅ **清除浏览器缓存**（或使用隐私模式）

### Q5: 为什么需要清除浏览器缓存？

**原因：**
- 浏览器缓存了 JavaScript 文件（auth-helper.js）
- 旧的 JavaScript 代码可能还在检查认证
- 清除缓存后，浏览器会下载最新的代码

## 📝 完整操作流程

### 第一次配置

```bash
# 1. 编辑 .env 文件
notepad .env

# 2. 设置 AUTH_MODE=enterprise
# 保存文件

# 3. 启动服务器
python run_server.py

# 4. 清除浏览器缓存（Ctrl+Shift+Delete）

# 5. 访问编辑器
# http://localhost:9527/editor
```

### 修改配置后

```bash
# 1. 停止服务器（Ctrl+C 或关闭窗口）

# 2. 编辑 .env 文件，修改配置

# 3. 重新启动服务器

# 4. 清除浏览器缓存

# 5. 重新访问
```

## 🔧 调试技巧

### 查看当前模式

**方法1：API端点**
```
http://localhost:9527/api/auth/mode
```

**方法2：浏览器控制台**
```javascript
// 打开浏览器开发者工具（F12）
// 在控制台运行：
fetch('/api/auth/mode').then(r => r.json()).then(console.log)
```

### 查看服务器日志

启动服务器时，注意查看：
```
Enterprise mode: Redirecting / to /editor
```

如果没有看到这个日志，说明配置可能没有生效。

### 检查环境变量

```bash
# Windows PowerShell
$env:AUTH_MODE

# Windows CMD
echo %AUTH_MODE%

# Linux/macOS
echo $AUTH_MODE
```

## ✅ 验证清单

配置完成后，按以下清单检查：

- [ ] `.env` 文件中 `AUTH_MODE=enterprise`
- [ ] 服务器已完全重启
- [ ] 浏览器缓存已清除
- [ ] 访问 `/api/auth/mode` 返回 `{"mode": "enterprise"}`
- [ ] 访问 `/editor` 直接进入编辑器（不跳转登录页）
- [ ] 服务器日志显示 "Enterprise mode"

## 🆘 如果还是不行

如果按照以上步骤仍然需要登录，请：

1. **检查 .env 文件位置**
   - 确保 `.env` 文件在项目根目录
   - 确保文件名是 `.env`（不是 `env` 或 `.env.txt`）

2. **检查文件编码**
   - 确保 `.env` 文件是 UTF-8 编码
   - 不要使用 Windows 记事本（可能添加BOM）

3. **手动测试API**
   ```bash
   # 访问模式检测端点
   curl http://localhost:9527/api/auth/mode
   ```

4. **查看服务器日志**
   - 检查是否有错误信息
   - 检查 AUTH_MODE 是否正确读取

5. **尝试直接访问**
   ```
   http://localhost:9527/editor
   ```
   如果后端配置正确，应该直接进入编辑器

---

**重要提示：清除浏览器缓存是最关键的步骤！** 🧹



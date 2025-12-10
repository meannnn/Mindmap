# Python 安装指南

## 🔍 问题诊断

运行 `python run_server.py` 没反应，通常是因为：
- ✗ **Python未安装**
- ✗ **Python未添加到PATH环境变量**

## ✅ 解决方案

### Windows 系统安装 Python

#### 方法一：从官网下载安装（推荐）

1. **访问Python官网**
   - 打开浏览器，访问：https://www.python.org/downloads/
   - 点击 "Download Python 3.x.x" 按钮（会自动下载最新版本）

2. **运行安装程序**
   - 双击下载的 `.exe` 文件
   - **重要：勾选 "Add Python to PATH"** ✅
   - 点击 "Install Now"

3. **验证安装**
   - 打开新的命令行窗口（重要：必须重新打开）
   - 运行：`python --version`
   - 应该显示：`Python 3.x.x`

#### 方法二：使用Microsoft Store安装

1. 打开 Microsoft Store
2. 搜索 "Python 3.11" 或 "Python 3.12"
3. 点击安装
4. 安装完成后会自动添加到PATH

### 验证安装

打开命令行（CMD 或 PowerShell），运行：

```bash
python --version
```

如果显示版本号（如 `Python 3.11.5`），说明安装成功！

如果显示 `'python' 不是内部或外部命令`，说明：
- Python未安装，或
- 未添加到PATH（需要重新安装并勾选"Add Python to PATH"）

## 🚀 安装完成后的步骤

### 1. 验证Python和pip

```bash
# 检查Python版本
python --version

# 检查pip版本
python -m pip --version
```

### 2. 安装项目依赖

```bash
# 进入项目目录
cd d:\MindMate\MindGraph-main\MindGraph-main

# 安装依赖（可能需要几分钟）
python -m pip install -r requirements.txt
```

### 3. 安装Playwright浏览器

```bash
# 安装Chromium浏览器（可能需要几分钟，会下载约150MB）
playwright install chromium
```

### 4. 配置环境变量

```bash
# 复制环境配置文件
copy env.example .env

# 编辑 .env 文件，添加你的API密钥
notepad .env
```

在 `.env` 文件中找到这一行：
```
QWEN_API_KEY=your-qwen-api-key-here
```

替换为你的实际API密钥：
```
QWEN_API_KEY=sk-xxxxxxxxxxxxx
```

### 5. 运行服务器

```bash
python run_server.py
```

如果一切正常，你会看到：
```
    ███╗   ███╗██╗███╗   ██╗██████╗  ██████╗ ██████╗  █████╗ ██████╗ ██╗  ██╗
    ...
Server ready at: http://localhost:9527
```

## 🔧 常见问题

### Q1: 安装时忘记勾选 "Add Python to PATH" 怎么办？

**解决方案：**
1. 重新运行Python安装程序
2. 选择 "Modify"（修改）
3. 勾选 "Add Python to PATH"
4. 完成修改

或者手动添加到PATH：
1. 右键"此电脑" → 属性 → 高级系统设置
2. 环境变量 → 系统变量 → Path → 编辑
3. 添加Python安装路径（通常是 `C:\Users\你的用户名\AppData\Local\Programs\Python\Python3x`）

### Q2: 安装后仍然提示"python不是内部或外部命令"

**解决方案：**
1. 关闭所有命令行窗口
2. 重新打开新的命令行窗口
3. 再次运行 `python --version`

如果还是不行，检查：
- Python是否真的安装了（在开始菜单搜索"Python"）
- PATH环境变量是否正确

### Q3: 使用 `python` 还是 `python3`？

**Windows系统：**
- 通常使用 `python` 即可
- 如果安装了多个版本，可能需要使用 `py` 命令

**Linux/macOS系统：**
- 通常使用 `python3`

### Q4: 安装依赖时很慢怎么办？

**使用国内镜像源：**

```bash
python -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q5: Playwright安装失败

**解决方案：**
```bash
# 先安装Playwright Python包
python -m pip install playwright

# 然后安装浏览器
python -m playwright install chromium
```

如果还是失败，可能需要管理员权限：
```bash
# 以管理员身份运行命令行
playwright install chromium
```

## 📝 快速检查清单

安装完成后，运行以下命令检查：

```bash
# 1. 检查Python
python --version

# 2. 检查pip
python -m pip --version

# 3. 检查关键依赖
python -c "import fastapi; print('FastAPI OK')"
python -c "import uvicorn; print('Uvicorn OK')"

# 4. 检查Playwright
python -c "from playwright.sync_api import sync_playwright; print('Playwright OK')"
```

如果所有命令都成功，说明环境配置正确！

## 🆘 需要帮助？

如果按照以上步骤仍然无法运行，请：

1. 运行诊断脚本：`python check_environment.py`
2. 查看错误信息
3. 检查日志文件：`logs/app.log` 和 `logs/uvicorn_error.log`

---

**提示：** 安装Python后，**必须重新打开命令行窗口**才能使用Python命令！




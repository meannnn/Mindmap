@echo off
chcp 65001 >nul
echo ============================================================
echo   MindGraph Python 环境检查
echo ============================================================
echo.

echo [1] 检查 Python 安装...
python --version >nul 2>&1
if %errorlevel% == 0 (
    echo ✓ Python 已安装
    python --version
    echo.
    goto :check_pip
) else (
    echo ✗ Python 未安装或未添加到 PATH
    echo.
    echo 请按以下步骤安装 Python:
    echo   1. 访问 https://www.python.org/downloads/
    echo   2. 下载 Python 3.8 或更高版本
    echo   3. 安装时务必勾选 "Add Python to PATH"
    echo   4. 安装完成后重新打开命令行窗口
    echo.
    pause
    exit /b 1
)

:check_pip
echo [2] 检查 pip 包管理器...
python -m pip --version >nul 2>&1
if %errorlevel% == 0 (
    echo ✓ pip 已安装
    python -m pip --version
    echo.
    goto :check_files
) else (
    echo ✗ pip 未安装
    echo   请重新安装 Python 并确保包含 pip
    echo.
    pause
    exit /b 1
)

:check_files
echo [3] 检查项目文件...
if exist "run_server.py" (
    echo ✓ run_server.py 存在
) else (
    echo ✗ run_server.py 不存在
    echo   请确保在项目根目录运行此脚本
    echo.
    pause
    exit /b 1
)

if exist "requirements.txt" (
    echo ✓ requirements.txt 存在
) else (
    echo ✗ requirements.txt 不存在
    echo.
    pause
    exit /b 1
)

echo.
echo ============================================================
echo   环境检查完成！
echo ============================================================
echo.
echo 下一步操作:
echo   1. 安装依赖: python -m pip install -r requirements.txt
echo   2. 安装浏览器: playwright install chromium
echo   3. 配置环境: copy env.example .env
echo   4. 编辑 .env 文件，设置 QWEN_API_KEY
echo   5. 运行服务器: python run_server.py
echo.
pause




#!/usr/bin/env python3
"""
MindGraph 环境诊断脚本
用于检查运行环境是否正确配置
"""

import sys
import os
import subprocess
import platform

def print_header(text):
    """打印标题"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def check_python():
    """检查Python安装"""
    print_header("1. 检查Python安装")
    
    version = sys.version_info
    print(f"✓ Python版本: {version.major}.{version.minor}.{version.micro}")
    print(f"  Python路径: {sys.executable}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"✗ 错误: Python版本过低！需要Python 3.8+，当前是 {version.major}.{version.minor}")
        return False
    else:
        print(f"✓ Python版本符合要求 (3.8+)")
        return True

def check_pip():
    """检查pip安装"""
    print_header("2. 检查pip包管理器")
    
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            print(f"✓ pip已安装")
            print(f"  {result.stdout.strip()}")
            return True
        else:
            print(f"✗ pip未正确安装")
            return False
    except Exception as e:
        print(f"✗ pip检查失败: {e}")
        return False

def check_dependencies():
    """检查关键依赖"""
    print_header("3. 检查关键依赖包")
    
    required_packages = {
        'fastapi': 'FastAPI',
        'uvicorn': 'Uvicorn',
        'playwright': 'Playwright',
        'dotenv': 'python-dotenv'
    }
    
    missing = []
    installed = []
    
    for module, package in required_packages.items():
        try:
            if module == 'dotenv':
                import dotenv
            elif module == 'playwright':
                import playwright
            else:
                __import__(module)
            installed.append(package)
            print(f"✓ {package}")
        except ImportError:
            missing.append(package)
            print(f"✗ {package} - 未安装")
    
    if missing:
        print(f"\n缺少的包: {', '.join(missing)}")
        print("请运行: pip install -r requirements.txt")
        return False
    else:
        print(f"\n✓ 所有关键依赖已安装")
        return True

def check_playwright_browser():
    """检查Playwright浏览器"""
    print_header("4. 检查Playwright浏览器")
    
    try:
        from playwright.sync_api import sync_playwright
        
        with sync_playwright() as p:
            try:
                browser = p.chromium.launch(headless=True)
                browser.close()
                print("✓ Chromium浏览器已安装")
                return True
            except Exception as e:
                print(f"✗ Chromium浏览器未安装或有问题")
                print(f"  错误: {e}")
                print("  请运行: playwright install chromium")
                return False
    except ImportError:
        print("✗ Playwright模块未安装")
        return False

def check_env_file():
    """检查环境配置文件"""
    print_header("5. 检查环境配置")
    
    env_file = ".env"
    example_file = "env.example"
    
    if not os.path.exists(example_file):
        print(f"✗ {example_file} 文件不存在")
        return False
    
    print(f"✓ {example_file} 存在")
    
    if not os.path.exists(env_file):
        print(f"✗ {env_file} 文件不存在")
        print(f"  请运行: copy env.example .env (Windows) 或 cp env.example .env (Linux/macOS)")
        return False
    
    print(f"✓ {env_file} 存在")
    
    # 检查关键配置
    try:
        with open(env_file, 'r', encoding='utf-8') as f:
            content = f.read()
            
        if 'QWEN_API_KEY=your-qwen-api-key-here' in content or 'QWEN_API_KEY=' not in content:
            print("⚠ 警告: QWEN_API_KEY 未配置或使用默认值")
            print("  请在 .env 文件中设置你的API密钥")
        else:
            print("✓ QWEN_API_KEY 已配置")
            
        return True
    except Exception as e:
        print(f"✗ 读取 .env 文件失败: {e}")
        return False

def check_project_files():
    """检查项目文件"""
    print_header("6. 检查项目文件")
    
    required_files = [
        'run_server.py',
        'main.py',
        'requirements.txt',
        'setup.py'
    ]
    
    missing = []
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - 文件不存在")
            missing.append(file)
    
    if missing:
        print(f"\n缺少的文件: {', '.join(missing)}")
        print("请确保在项目根目录运行此脚本")
        return False
    else:
        print(f"\n✓ 所有必需文件存在")
        return True

def check_port():
    """检查端口是否被占用"""
    print_header("7. 检查端口占用")
    
    port = 9527
    
    try:
        import socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('localhost', port))
        sock.close()
        
        if result == 0:
            print(f"⚠ 警告: 端口 {port} 已被占用")
            print(f"  可能已有服务器在运行，或需要更换端口")
            return False
        else:
            print(f"✓ 端口 {port} 可用")
            return True
    except Exception as e:
        print(f"⚠ 无法检查端口: {e}")
        return True  # 不阻止运行

def print_summary(results):
    """打印总结"""
    print_header("诊断总结")
    
    all_ok = all(results.values())
    
    if all_ok:
        print("✓ 所有检查通过！可以运行服务器了")
        print("\n运行命令:")
        print("  python run_server.py")
    else:
        print("✗ 发现以下问题需要解决:")
        print()
        for check, passed in results.items():
            status = "✓" if passed else "✗"
            print(f"  {status} {check}")
        
        print("\n解决步骤:")
        if not results.get('Python'):
            print("  1. 安装Python 3.8+: https://www.python.org/downloads/")
            print("  2. 安装时勾选 'Add Python to PATH'")
        if not results.get('pip'):
            print("  1. 重新安装Python，确保包含pip")
        if not results.get('依赖'):
            print("  1. 运行: pip install -r requirements.txt")
        if not results.get('Playwright'):
            print("  1. 运行: playwright install chromium")
        if not results.get('环境配置'):
            print("  1. 运行: copy env.example .env (Windows)")
            print("  2. 编辑 .env 文件，设置 QWEN_API_KEY")
        if not results.get('项目文件'):
            print("  1. 确保在项目根目录运行脚本")

def main():
    """主函数"""
    print("\n" + "=" * 60)
    print("  MindGraph 环境诊断工具")
    print("=" * 60)
    print(f"\n系统信息:")
    print(f"  操作系统: {platform.system()} {platform.release()}")
    print(f"  架构: {platform.machine()}")
    print(f"  当前目录: {os.getcwd()}")
    
    results = {
        'Python': check_python(),
        'pip': check_pip(),
        '依赖': check_dependencies(),
        'Playwright': check_playwright_browser(),
        '环境配置': check_env_file(),
        '项目文件': check_project_files(),
        '端口': check_port()
    }
    
    print_summary(results)
    
    print("\n" + "=" * 60)
    print()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n诊断被用户中断")
    except Exception as e:
        print(f"\n✗ 诊断过程中出错: {e}")
        import traceback
        traceback.print_exc()




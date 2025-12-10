#!/usr/bin/env python3
"""
检查认证配置是否正确加载
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

print("=" * 60)
print("认证配置检查")
print("=" * 60)
print()

# 检查 .env 文件
env_file = ".env"
if os.path.exists(env_file):
    print(f"✓ .env 文件存在: {env_file}")
    
    # 读取 .env 文件内容
    with open(env_file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # 查找 AUTH_MODE
    auth_mode_lines = [line for line in content.split('\n') if 'AUTH_MODE' in line and not line.strip().startswith('#')]
    
    if auth_mode_lines:
        print(f"\n找到 AUTH_MODE 配置:")
        for line in auth_mode_lines:
            print(f"  {line.strip()}")
    else:
        print("\n⚠ 警告: 未找到 AUTH_MODE 配置")
else:
    print(f"✗ .env 文件不存在: {env_file}")
    print("  请先复制 env.example 到 .env")

print()

# 检查环境变量
auth_mode = os.getenv("AUTH_MODE", "未设置")
print(f"当前 AUTH_MODE 环境变量值: {auth_mode}")

print()
print("=" * 60)
print("诊断结果")
print("=" * 60)

if auth_mode.lower() == "enterprise":
    print("✓ 配置正确！AUTH_MODE=enterprise")
    print()
    print("如果仍然需要登录，请检查:")
    print("  1. 服务器是否已重启？")
    print("  2. 浏览器缓存是否已清除？")
    print("  3. 是否访问了正确的URL？")
    print()
    print("建议操作:")
    print("  1. 完全停止服务器（关闭终端窗口）")
    print("  2. 清除浏览器缓存（Ctrl+Shift+Delete）")
    print("  3. 重新启动服务器: python run_server.py")
    print("  4. 访问: http://localhost:9527/editor")
elif auth_mode == "未设置":
    print("✗ AUTH_MODE 未设置")
    print("  请在 .env 文件中添加: AUTH_MODE=enterprise")
else:
    print(f"⚠ 当前模式: {auth_mode}")
    print("  要启用免登录，请设置为: AUTH_MODE=enterprise")

print()
print("=" * 60)



#!/usr/bin/env python3
"""
初始化数据脚本
运行此脚本来加载初始数据到数据库
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.core.database import create_tables
from app.services.data_loader import data_loader
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def main():
    """主函数"""
    print("🚀 开始初始化雅思作文批改系统数据...")
    
    try:
        # 1. 创建数据库表
        print("📊 创建数据库表...")
        create_tables()
        print("✅ 数据库表创建完成")
        
        # 2. 加载初始数据
        print("📚 加载初始数据...")
        data_loader.load_all_data()
        print("✅ 初始数据加载完成")
        
        print("🎉 系统初始化完成！")
        print("\n📋 已加载的数据包括:")
        print("   • 雅思评分标准 (Band Descriptors)")
        print("   • 范文库 (Sample Essays)")
        print("   • 词汇资源 (Vocabulary Resources)")
        print("   • 语法规则 (Grammar Rules)")
        
        print("\n🔧 下一步:")
        print("   1. 启动后端服务: python main.py")
        print("   2. 启动前端服务: cd frontend && npm run dev")
        print("   3. 访问 http://localhost:3000")
        
    except Exception as e:
        print(f"❌ 初始化失败: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()

#!/bin/bash
echo "🧹 清理旧结果..."
rm -rf ./allure-results

echo "🧪 运行所有测试..."
pytest tests/ --alluredir=./allure-results -v

if [ $? -ne 0 ]; then
    echo "❌ 测试失败，跳过报告。"
    exit 1
fi

echo "📊 生成并启动 Allure 报告..."
# 后台启动，不阻塞终端
./allure-2.35.1/bin/allure serve ./allure-results > /dev/null 2>&1 &
sleep 3  # 等待服务启动
open http://localhost:59123  # macOS 自动打开浏览器
echo "✅ 报告已启动！浏览器已打开。"
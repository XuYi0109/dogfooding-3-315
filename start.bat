@echo off
chcp 65001 >nul
echo ========================================
echo   学生成绩管理系统 - 启动脚本
echo ========================================
echo.

REM 检查 Python 是否安装
where python >nul 2>&1
if %errorlevel% == 0 (
    echo [信息] 检测到 Python，正在启动程序...
    python student_manager.py
    goto :end
)

where python3 >nul 2>&1
if %errorlevel% == 0 (
    echo [信息] 检测到 Python3，正在启动程序...
    python3 student_manager.py
    goto :end
)

where py >nul 2>&1
if %errorlevel% == 0 (
    echo [信息] 检测到 Py Launcher，正在启动程序...
    py student_manager.py
    goto :end
)

echo [错误] 未检测到 Python！
echo.
echo ========================================
echo   安装指南
echo ========================================
echo.
echo 方法 1: 从 Microsoft Store 安装 (推荐)
echo   1. 打开 Microsoft Store
echo   2. 搜索 "Python"
echo   3. 安装 "Python 3.x"
echo.
echo 方法 2: 从官网安装
echo   1. 访问 https://www.python.org/downloads/
echo   2. 下载并安装 Python 3.6 或更高版本
echo   3. 安装时请勾选 "Add Python to PATH"
echo.
echo 方法 3: 使用 Anaconda
echo   1. 访问 https://www.anaconda.com/download
echo   2. 下载并安装 Anaconda
echo   3. 使用 Anaconda Prompt 运行本程序
echo.
echo ========================================
echo   程序说明
echo ========================================
echo 这是一个基于 Python tkinter 的学生成绩管理系统
echo 功能包括:
echo   - 添加学生信息
echo   - 录入成绩 (语文、数学、英语)
echo   - 计算班级平均分
echo   - 导出 JSON 格式报告
echo.
echo 依赖：Python 内置 tkinter 库，无需额外安装
echo ========================================
echo.
pause

:end

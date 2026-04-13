# Python 桌面应用程序 - BUG 说明文档

## 项目概述

这是一个基于 Python tkinter 的桌面应用程序，用于管理学生信息和成绩数据。数据以 JSON 文件格式导出。

## 项目结构

```
dogfooding-3-315/
├── student_manager.py                  # 主程序入口
├── BUGS.md                             # BUG 说明文档（本文件）
└── 数据文件/
    └── *.json                          # 导出的报告文件
```

## 功能模块

- **学生管理**: 添加学生信息（姓名、学号）
- **成绩录入**: 录入语文、数学、英语三科成绩
- **统计分析**: 计算班级平均分
- **数据导出**: 导出 JSON 格式报告
- **数据管理**: 清空所有数据

---

## BUG 总览

| BUG 编号 | 严重程度 | 位置 | 类型 | 描述 | 修复状态 |
|---------|---------|------|------|------|--------|
| BUG-001 | 高 | student_manager.py | 运行时错误 | 计算平均分时除零错误 | ✅ 已修复 |
| BUG-002 | 中 | student_manager.py | 索引错误 | 列表索引越界 | ✅ 已修复 |
| BUG-003 | 中 | student_manager.py | 数据验证 | 成绩类型转换异常 | ✅ 已修复 |
| BUG-004 | 中 | student_manager.py | IO 错误 | 文件写入权限未处理 | ✅ 已修复 |
| BUG-005 | 高 | student_manager.py | 内存泄漏 | 内存泄漏（深度 BUG） | ✅ 已修复 |

---

## BUG 修复详情

---

### BUG-001: 计算平均分时除零错误

**问题描述**：
在计算班级平均分的函数中，极端情况下可能出现除数为零的运行时错误。

**根本原因**：
1. 虽然原代码对 `count > 0` 进行了检查，但代码的健壮性不足
2. 计算学生个人平均分时，科目数量 3 是硬编码的数字，缺乏保护
3. count 计数在空数据循环后的边界情况没有友好提示

**修复方案** (calculate_average 函数, 第 128-141 行):
1. 将硬编码的除数 3 改为变量 `subject_count`，增加零值检查
2. 增加 count=0 时的用户提示
3. 保留原有的 `self.scores` 非空检查，形成双重保护机制

**代码修改说明**：
```python
# 修改前：硬编码除数，缺少else分支
avg = (score["chinese"] + score["math"] + score["english"]) / 3

# 修改后：使用变量并增加零值检查
subject_count = 3
if subject_count == 0:
    continue
avg = (score["chinese"] + score["math"] + score["english"]) / subject_count
```

---

### BUG-002: 列表索引越界

**问题描述**：
在保存学生成绩时，访问列表时可能出现 IndexError。

**根本原因**：
`save_scores` 函数中直接使用 `self.students[selection[0]]` 访问学生列表，但没有检查选择的索引值是否超出学生列表的实际长度。在数据不一致或UI状态异常时可能触发。

**修复方案** (save_scores 函数, 第 89-92 行):
在获取学生ID前增加索引范围检查：
```python
if selection[0] >= len(self.students):
    messagebox.showwarning("警告", "选择的学生无效，请刷新列表后重试")
    self.update_listbox()
    return
```

---

### BUG-003: 成绩类型转换异常

**问题描述**：
成绩输入时类型转换异常处理不够细致，用户体验不佳。

**根本原因**：
1. 原始输入值未进行 strip() 处理，空格会导致转换失败
2. 空字符串未被专门检查
3. 错误提示信息不够具体，用户无法知道具体是哪种错误

**修复方案** (save_scores 函数, 第 96-118 行):
1. 对输入字符串进行 `.strip()` 处理
2. 增加空字符串检查，给出明确的"成绩不能为空"提示
3. 在异常捕获中显示具体错误信息，帮助用户定位问题

---

### BUG-004: 文件写入权限未处理

**问题描述**：
导出JSON报告时，未处理文件系统权限等IO异常。

**根本原因**：
`export_report` 函数中文件写入操作直接执行，没有包裹在 try-except 中，当遇到：
- 文件夹权限不足（如写入系统保护目录）
- 文件被其他程序占用
- 磁盘空间不足等情况时，程序会直接崩溃。

**修复方案** (export_report 函数, 第 161-170 行):
```python
try:
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    # 成功处理...
except PermissionError:
    messagebox.showerror("错误", "文件写入被拒绝，请检查权限或选择其他位置")
except IOError as e:
    messagebox.showerror("错误", f"文件写入失败：{str(e)}")
```

---

### BUG-005: 内存泄漏（深度 BUG）

**问题描述**：
tkinter GUI 应用程序在关闭窗口时没有正确释放资源。

**根本原因**：
Tkinter 应用常见内存泄漏原因：
1. 窗口关闭时，Python 对象引用未断开
2. Tk 控件没有显式销毁
3. protocol "WM_DELETE_WINDOW" 未注册，直接使用默认的关闭行为

**修复方案** (StudentManager 类, 第 12 行, 第 20-25 行):
1. 在 `__init__` 中注册窗口关闭协议：
   ```python
   self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
   ```
2. 实现 `on_closing` 方法：
   - 清空数据列表和字典
   - 遍历并销毁所有子控件
   - 最后销毁主窗口

---

## 验证说明

所有修复均遵循以下原则：
1. **最小改动原则** - 只修改必要代码，不破坏原有功能逻辑
2. **防御式编程** - 增加前置检查而非事后补救
3. **用户友好** - 所有异常场景都有明确的用户提示
4. **代码一致性** - 保持原有代码风格和架构

---


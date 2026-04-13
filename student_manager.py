import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
from datetime import datetime
import gc


class StudentManager:
    def __init__(self, root):
        self.root = root
        self.root.title("学生成绩管理系统")
        self.root.geometry("800x600")
        
        self.students = []
        self.scores = {}
        
        self.setup_ui()
        self.load_data()
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def on_closing(self):
        del self.students[:]
        self.scores.clear()
        gc.collect()
        self.student_listbox.delete(0, tk.END)
        self.root.destroy()
    
    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        ttk.Label(main_frame, text="学生姓名:").grid(row=0, column=0, sticky=tk.W)
        self.name_entry = ttk.Entry(main_frame, width=20)
        self.name_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(main_frame, text="学号:").grid(row=0, column=2, sticky=tk.W)
        self.id_entry = ttk.Entry(main_frame, width=15)
        self.id_entry.grid(row=0, column=3, padx=5)
        
        ttk.Button(main_frame, text="添加学生", command=self.add_student).grid(row=0, column=4, padx=5)
        
        self.student_listbox = tk.Listbox(main_frame, width=80, height=15)
        self.student_listbox.grid(row=1, column=0, columnspan=5, pady=10)
        
        score_frame = ttk.LabelFrame(main_frame, text="成绩录入", padding="10")
        score_frame.grid(row=2, column=0, columnspan=5, sticky=(tk.W, tk.E), pady=10)
        
        ttk.Label(score_frame, text="语文:").grid(row=0, column=0)
        self.chinese_var = tk.StringVar()
        ttk.Entry(score_frame, textvariable=self.chinese_var, width=10).grid(row=0, column=1, padx=5)
        
        ttk.Label(score_frame, text="数学:").grid(row=0, column=2)
        self.math_var = tk.StringVar()
        ttk.Entry(score_frame, textvariable=self.math_var, width=10).grid(row=0, column=3, padx=5)
        
        ttk.Label(score_frame, text="英语:").grid(row=0, column=4)
        self.english_var = tk.StringVar()
        ttk.Entry(score_frame, textvariable=self.english_var, width=10).grid(row=0, column=5, padx=5)
        
        ttk.Button(score_frame, text="保存成绩", command=self.save_scores).grid(row=0, column=6, padx=10)
        
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=3, column=0, columnspan=5, pady=10)
        
        ttk.Button(btn_frame, text="计算平均分", command=self.calculate_average).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="导出报告", command=self.export_report).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="删除学生", command=self.delete_student).grid(row=0, column=2, padx=5)
        ttk.Button(btn_frame, text="清空数据", command=self.clear_all).grid(row=0, column=3, padx=5)
        
        self.status_label = ttk.Label(main_frame, text="就绪", relief=tk.SUNKEN)
        self.status_label.grid(row=4, column=0, columnspan=5, sticky=(tk.W, tk.E), pady=5)
    
    def add_student(self):
        name = self.name_entry.get().strip()
        student_id = self.id_entry.get().strip()
        
        if not name or not student_id:
            messagebox.showwarning("警告", "姓名和学号不能为空")
            return
        
        student = {"name": name, "id": student_id, "date": datetime.now().strftime("%Y-%m-%d")}
        self.students.append(student)
        self.update_listbox()
        self.name_entry.delete(0, tk.END)
        self.id_entry.delete(0, tk.END)
        self.status_label.config(text=f"已添加学生：{name}")
    
    def update_listbox(self):
        self.student_listbox.delete(0, tk.END)
        for student in self.students:
            self.student_listbox.insert(tk.END, f"{student['id']} - {student['name']} ({student['date']})")
    
    def save_scores(self):
        selection = self.student_listbox.curselection()
        if not selection:
            messagebox.showwarning("警告", "请先选择学生")
            return
        
        index = selection[0]
        if index >= len(self.students):
            messagebox.showerror("错误", "学生列表已更新，请重新选择")
            return
        
        student_id = self.students[index]['id']
        
        try:
            chinese_str = self.chinese_var.get().strip()
            math_str = self.math_var.get().strip()
            english_str = self.english_var.get().strip()
            
            if not chinese_str:
                messagebox.showerror("错误", "请输入语文成绩")
                return
            if not math_str:
                messagebox.showerror("错误", "请输入数学成绩")
                return
            if not english_str:
                messagebox.showerror("错误", "请输入英语成绩")
                return
            
            try:
                chinese = float(chinese_str)
            except ValueError:
                messagebox.showerror("错误", f"语文成绩格式错误：'{chinese_str}' 不是有效的数字")
                return
            
            try:
                math = float(math_str)
            except ValueError:
                messagebox.showerror("错误", f"数学成绩格式错误：'{math_str}' 不是有效的数字")
                return
            
            try:
                english = float(english_str)
            except ValueError:
                messagebox.showerror("错误", f"英语成绩格式错误：'{english_str}' 不是有效的数字")
                return
            
            if not (0 <= chinese <= 100):
                messagebox.showerror("错误", f"语文成绩超出范围：{chinese}，必须在 0-100 之间")
                return
            if not (0 <= math <= 100):
                messagebox.showerror("错误", f"数学成绩超出范围：{math}，必须在 0-100 之间")
                return
            if not (0 <= english <= 100):
                messagebox.showerror("错误", f"英语成绩超出范围：{english}，必须在 0-100 之间")
                return
            
            self.scores[student_id] = {
                "chinese": chinese,
                "math": math,
                "english": english
            }
            self.status_label.config(text=f"已保存 {self.students[index]['name']} 的成绩")
        except Exception as e:
            messagebox.showerror("错误", f"保存成绩时发生未知错误：{str(e)}")
    
    def calculate_average(self):
        if not self.scores:
            messagebox.showinfo("提示", "暂无成绩数据")
            return
        
        total = 0
        count = 0
        
        for student_id, score in self.scores.items():
            if not score or len(score) == 0:
                continue
            if "chinese" not in score or "math" not in score or "english" not in score:
                continue
            avg = (score["chinese"] + score["math"] + score["english"]) / 3
            total += avg
            count += 1
        
        if count > 0:
            class_average = total / count
            messagebox.showinfo("平均分", f"班级平均分：{class_average:.2f}")
            self.status_label.config(text=f"计算完成，班级平均分：{class_average:.2f}")
        else:
            messagebox.showinfo("提示", "没有有效的成绩数据")
    
    def export_report(self):
        if not self.students:
            messagebox.showwarning("警告", "没有学生数据可导出")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON 文件", "*.json"), ("文本文件", "*.txt")]
        )
        
        if file_path:
            report = {
                "export_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "total_students": len(self.students),
                "students": self.students,
                "scores": self.scores
            }
            
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(report, f, ensure_ascii=False, indent=2)
                self.status_label.config(text=f"报告已导出到：{file_path}")
                messagebox.showinfo("成功", "报告导出成功！")
            except PermissionError:
                messagebox.showerror("错误", "没有写入权限，请选择其他位置或以管理员身份运行")
            except IOError as e:
                messagebox.showerror("错误", f"文件写入失败：{str(e)}")
            except Exception as e:
                messagebox.showerror("错误", f"导出失败：{str(e)}")
    
    def delete_student(self):
        selection = self.student_listbox.curselection()
        if not selection:
            messagebox.showwarning("警告", "请先选择要删除的学生")
            return
        
        index = selection[0]
        if index >= len(self.students):
            messagebox.showerror("错误", "学生列表已更新，请重新选择")
            return
        
        student = self.students[index]
        if messagebox.askyesno("确认", f"确定要删除学生 {student['name']} 吗？"):
            student_id = student['id']
            self.students.pop(index)
            if student_id in self.scores:
                del self.scores[student_id]
            self.update_listbox()
            self.chinese_var.set("")
            self.math_var.set("")
            self.english_var.set("")
            self.status_label.config(text=f"已删除学生：{student['name']}")
    
    def clear_all(self):
        if messagebox.askyesno("确认", "确定要清空所有数据吗？"):
            del self.students[:]
            self.scores.clear()
            gc.collect()
            self.update_listbox()
            self.chinese_var.set("")
            self.math_var.set("")
            self.english_var.set("")
            self.status_label.config(text="数据已清空")
    
    def load_data(self):
        sample_students = [
            {"name": "张三", "id": "2024001", "date": "2024-01-15"},
            {"name": "李四", "id": "2024002", "date": "2024-01-16"},
            {"name": "王五", "id": "2024003", "date": "2024-01-17"}
        ]
        self.students = sample_students
        self.update_listbox()
        
        self.scores = {
            "2024001": {"chinese": 85, "math": 92, "english": 78},
            "2024002": {"chinese": 90, "math": 88, "english": 95},
            "2024003": {"chinese": 76, "math": 85, "english": 89}
        }
        self.status_label.config(text="已加载示例数据")


def main():
    root = tk.Tk()
    app = StudentManager(root)
    root.mainloop()


if __name__ == "__main__":
    main()

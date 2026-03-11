import os
import json

def generate_software_from_request(request_text, files_data=None):
    code_template = f"""
# 自动生成的软件示例
# 需求: {request_text}

def main():
    print("这是根据需求生成的软件示例")
    print("文件数据:", {files_data})

if __name__ == "__main__":
    main()
"""
    return code_template

def generate_math_coach_task(files_data=None):
    tasks = []
    if files_data:
        for fname, content in files_data.items():
            tasks.append(f"题目来自 {fname}: {content[:50]} ...")
    else:
        tasks.append("默认数学题: 1+1=?")
    return tasks

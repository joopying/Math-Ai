from backend.ai_module import generate_software_from_request, generate_math_coach_task
from backend.file_reader import read_server_files
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import os

# 创建 FastAPI 应用
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 本地目录配置
SERVER_FILES_DIR = "../data"       # 教材/项目文件目录
SAVE_DIR = "../generated"          # AI 生成的软件保存目录

# 确保生成目录存在
os.makedirs(SAVE_DIR, exist_ok=True)

# --------------------
# 接口：根据需求生成软件
# --------------------
@app.post("/generate_software")
async def generate_software(request: Request):
    data = await request.json()
    user_req = data.get("request", "")
    files_data = read_server_files(SERVER_FILES_DIR)
    code = generate_software_from_request(user_req, files_data)
    file_path = os.path.join(SAVE_DIR, "generated_software.py")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(code)
    return {"status": "success", "path": file_path, "code": code}

# --------------------
# 接口：生成数学题
# --------------------
@app.get("/math_tasks")
async def math_tasks():
    files_data = read_server_files(SERVER_FILES_DIR)
    tasks = generate_math_coach_task(files_data)
    return {"tasks": tasks}

# --------------------
# 接口：列出服务器项目文件
# --------------------
@app.get("/server_files")
async def list_server_files():
    files = read_server_files(SERVER_FILES_DIR)
    return {"files": files}

# --------------------
# 接口：AI 修改/扩展项目
# --------------------
@app.post("/modify_project")
async def modify_project(request: Request):
    data = await request.json()
    user_req = data.get("request", "")
    files_data = read_server_files(SERVER_FILES_DIR)
    # AI 生成新的代码或修改现有代码
    modified_code = generate_software_from_request(user_req, files_data)
    # 保存修改到项目目录
    file_path = os.path.join(SERVER_FILES_DIR, "ai_modified_project.py")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(modified_code)
    return {"status": "success", "path": file_path, "modified_code": modified_code}

async function generateSoftware() {
    const req = document.getElementById("request_text").value;
    if (!req) {
        alert("请先输入需求");
        return;
    }
    try {
        const resp = await fetch("http://127.0.0.1:8001/generate_software", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({request: req})
        });
        const data = await resp.json();
        document.getElementById("software_result").textContent = data.code + "\n\n已保存到: " + data.path;
    } catch (err) {
        document.getElementById("software_result").textContent = "请求失败，请确认后端已启动。\n" + err;
    }
}

async function loadTasks() {
    try {
        const resp = await fetch("http://127.0.0.1:8001/math_tasks");
        const data = await resp.json();
        document.getElementById("tasks_result").textContent = data.tasks.join("\n");
    } catch (err) {
        document.getElementById("tasks_result").textContent = "请求失败，请确认后端已启动。\n" + err;
    }
}

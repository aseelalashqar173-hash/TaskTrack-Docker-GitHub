from flask import Flask, jsonify, request, render_template_string
from uuid import uuid4

app = Flask(__name__)
tasks = {}

PAGE = """
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TaskTrack</title>
<style>
body{font:16px Arial;background:#f3f5f9;margin:0;color:#202938}.wrap{max-width:760px;margin:55px auto;background:white;padding:30px;border-radius:14px;box-shadow:0 8px 30px #15223812}
h1{margin-top:0;color:#243b63}form{display:flex;gap:10px}input{flex:1;padding:12px;border:1px solid #ccd3df;border-radius:7px}button{padding:11px 17px;background:#315b9a;color:white;border:0;border-radius:7px;cursor:pointer}
li{padding:12px;border-bottom:1px solid #eee;display:flex;justify-content:space-between;gap:10px}.done{text-decoration:line-through;color:#8290a3}.hint{color:#68758a;font-size:14px}
</style></head><body><main class="wrap"><h1>TaskTrack</h1><p>Simple task manager running in a Docker container.</p>
<form id="add"><input id="title" placeholder="What needs to be done?" required maxlength="120"><button>Add task</button></form>
<ul id="tasks"></ul><p class="hint">API: GET /api/tasks · GET /health</p></main>
<script>
async function refresh(){let r=await fetch('/api/tasks');let data=await r.json();document.querySelector('#tasks').innerHTML=data.map(t=>`<li><span class="${t.done?'done':''}">${t.title}</span><span><button onclick="toggleTask('${t.id}')">${t.done?'Undo':'Done'}</button> <button onclick="deleteTask('${t.id}')">Delete</button></span></li>`).join('')}
document.querySelector('#add').addEventListener('submit',async e=>{e.preventDefault();await fetch('/api/tasks',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({title:document.querySelector('#title').value})});document.querySelector('#title').value='';refresh()});
async function toggleTask(id){await fetch('/api/tasks/'+id,{method:'PATCH'});refresh()}
async function deleteTask(id){await fetch('/api/tasks/'+id,{method:'DELETE'});refresh()}
refresh();
</script></body></html>
"""

@app.get("/")
def home():
    return render_template_string(PAGE)

@app.get("/health")
def health():
    return jsonify(status="ok", service="TaskTrack")

@app.get("/api/tasks")
def list_tasks():
    return jsonify(list(tasks.values()))

@app.post("/api/tasks")
def create_task():
    data = request.get_json(silent=True) or {}
    title = str(data.get("title", "")).strip()
    if not title:
        return jsonify(error="title is required"), 400
    task = {"id": str(uuid4()), "title": title[:120], "done": False}
    tasks[task["id"]] = task
    return jsonify(task), 201

@app.patch("/api/tasks/<task_id>")
def toggle_task(task_id):
    if task_id not in tasks:
        return jsonify(error="task not found"), 404
    tasks[task_id]["done"] = not tasks[task_id]["done"]
    return jsonify(tasks[task_id])

@app.delete("/api/tasks/<task_id>")
def remove_task(task_id):
    if task_id not in tasks:
        return jsonify(error="task not found"), 404
    del tasks[task_id]
    return jsonify(message="task deleted")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

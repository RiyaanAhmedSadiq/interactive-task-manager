from flask import Flask, render_template, request, redirect

app =  Flask (__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        new_task = request.form.get("task_content")
        
        if new_task:
            tasks.append(new_task)
            
            return redirect("/")
        
    return render_template("index.html", placeholder_tasks=tasks)

@app.route("/delete/<int:task_index>", methods=["POST"])
def delete_task(task_index):
    # 1. Double check that the index actually exists within our list boundaries
    if 0 <= task_index < len(tasks):
        # 2. Pop (remove) the item out of the list using its tracking number
        tasks.pop(task_index)
        
    # 3. Bounce the user right back to the homepage to show the updated list
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)

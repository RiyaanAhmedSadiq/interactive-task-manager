# ⚡ Interactive Task Manager

A responsive, animated Full-Stack web application built to practice handling CRUD logic, dynamic backend routing, and component styling.

---

## 🛠️ Tech Stack

* **Backend:** Python with Flask
* **Templating:** Jinja2 (for rendering dynamic list items)
* **Frontend CSS:** Tailwind CSS (Utility classes)
* **Animations:** Custom CSS Keyframes & Tailwind Transitions

---

## 🚀 Core Features

### 1. Full-Stack Data Flow
When a user types a task and clicks "Add Task", the data travels from the frontend HTML form via a `POST` request to the backend Python script. The server adds the text to a list and refreshes the page to show the updated data.

### 2. Precise Task Deletion
Each task item is assigned a unique tracking number based on its position in the Python list using Jinja2's zero-based indexing (`loop.index0`). Clicking the "✕" button sends that specific index number to a dynamic Flask route (`/delete/<int:task_index>`), allowing Python to remove the correct item using `.pop()`.

### 3. Animated UI/UX
* **Hover Effects:** Task rows smoothly lift upward, darken their background, and glow indigo when hovered over.
* **Micro-interactions:** The "Add Task" button physically scales down slightly when clicked to create a realistic, tactile button-press feel, and the side arrow glides forward on hover.

---

## 📔 My Takeaways from this Project

I built this project to break out of the standard terminal-based Python scripts we usually do in first-year university modules and actually build something visual. 

Key personal milestones from this build:
* **Handling Data Traffic:** It finally clicked how frontend HTML forms and backend Python code talk to each other. Learning how a user's click translates into data shifting into a Python list via `POST` requests was a massive eye-opener.
* **Dynamic Indexing:** Figuring out how to delete a specific task by tracking its exact list position with Jinja2's zero-based indexing (`loop.index0`) was a great lesson in logic routing. Fixing the syntax bugs during the routing phase taught me a lot about debugging network paths.
* **Modern UI Work:** Instead of writing hundreds of lines of messy custom CSS, I learned how to use Tailwind CSS utility classes to build a clean, interactive dark-mode dashboard. Adding smooth micro-interactions (like the button scaling down on a click and the hover floating effects) made the app feel alive rather than static.
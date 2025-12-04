const API = "http://127.0.0.1:5000";
let user = localStorage.getItem("user");

function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    fetch(`${API}/login`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({username, password})
    })
    .then(res => res.json())
    .then(res => {
        document.getElementById("msg").innerText = res.message;
        if (res.status === "success") {
            localStorage.setItem("user", username);
            window.location = "todo.html";
        }
    });
}

function signup() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    fetch(`${API}/signup`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({username, password})
    })
    .then(res => res.json())
    .then(res => {
        document.getElementById("msg").innerText = res.message;
    });
}

if (window.location.pathname.includes("todo.html")) {
    document.getElementById("title").innerText = user + "'s Tasks";
    loadTasks();
}

function loadTasks() {
    fetch(`${API}/tasks/${user}`)
    .then(res => res.json())
    .then(tasks => {
        const list = document.getElementById("taskList");
        list.innerHTML = "";
        tasks.forEach(t => {
            list.innerHTML += `
                <li>
                    <span>${t.text}</span>
                    <div>
                        <button onclick="editTask(${t.id})">Edit</button>
                        <button onclick="deleteTask(${t.id})">Delete</button>
                    </div>
                </li>`;
        });
    });
}

function addTask() {
    const text = document.getElementById("newTask").value;
    fetch(`${API}/tasks/${user}`, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({text})
    })
    .then(() => loadTasks());
}

function deleteTask(id) {
    fetch(`${API}/tasks/${user}/${id}`, { method: "DELETE" })
    .then(() => loadTasks());
}

function editTask(id) {
    const newText = prompt("Edit task:");
    fetch(`${API}/tasks/${user}/${id}`, {
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({text: newText})
    })
    .then(() => loadTasks());
}

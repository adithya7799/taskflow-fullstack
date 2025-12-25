import { useEffect, useState } from "react";
import { getTasks, createTask, deleteTask } from "../api/tasks";
import Comments from "./Comments";

function Tasks({ projectId }) {
  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");

  const fetchTasks = async () => {
    const res = await getTasks(projectId);
    setTasks(res.data);
  };

  const handleCreate = async (e) => {
    e.preventDefault();
    await createTask(projectId, {
      title,
      status: "todo",
      priority: "medium",
    });
    setTitle("");
    fetchTasks();
  };

  useEffect(() => {
    fetchTasks();
  }, [projectId]);

  return (
    <div className="card">
      <h3>Tasks</h3>

      <form onSubmit={handleCreate}>
        <input
          placeholder="Task name"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />
        <button>Add</button>
      </form>

      {tasks.map(t => (
        <div key={t.id} className="task">
          <span>{t.title}</span>
          <button onClick={() => deleteTask(t.id)}>❌</button>
          <Comments taskId={t.id} />
        </div>
      ))}
    </div>
  );
}

export default Tasks;

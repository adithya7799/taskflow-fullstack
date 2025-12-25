import { useEffect, useState } from "react";
import { getProjects, createProject } from "../api/projects";
import Tasks from "../components/Tasks";

function Projects() {
  const [projects, setProjects] = useState([]);
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");
  const [selectedProject, setSelectedProject] = useState(null);

  const fetchProjects = async () => {
    const res = await getProjects();
    setProjects(res.data.results);
  };

  const handleCreate = async (e) => {
    e.preventDefault();
    await createProject({ name, description });
    setName("");
    setDescription("");
    fetchProjects();
  };

  useEffect(() => {
    fetchProjects();
  }, []);

  return (
    <div>
      <div className="card">
        <h3>Create Project</h3>
        <form onSubmit={handleCreate}>
          <input placeholder="Project name" value={name}
            onChange={(e) => setName(e.target.value)} />
          <input placeholder="Description" value={description}
            onChange={(e) => setDescription(e.target.value)} />
          <button>Create</button>
        </form>
      </div>

      <div className="card">
        <h3>Projects</h3>
        {projects.map(p => (
          <div key={p.id}>
            <b onClick={() => setSelectedProject(p.id)} style={{cursor: "pointer"}}>
              {p.name}
            </b>
          </div>
        ))}
      </div>

      {selectedProject && <Tasks projectId={selectedProject} />}
    </div>
  );
}

export default Projects;

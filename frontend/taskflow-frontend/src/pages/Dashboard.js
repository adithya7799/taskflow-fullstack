import Projects from "./Projects";
import { logout } from "../utils/auth";

function Dashboard() {
  return (
    <div className="container">
      <h1>Dashboard</h1>
      <button className="logout-btn" onClick={() => {
        logout();
        window.location.href = "/";
      }}>
        Logout
      </button>

      <Projects />
    </div>
  );
}

export default Dashboard;

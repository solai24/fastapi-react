import { useAuth } from "../auth/AuthContext";
import FileUpload from "../components/FileUpload";

export default function Dashboard() {
  const { logout } = useAuth();

  return (
    <div>
      <h1>Dashboard</h1>
      <FileUpload />
      <button onClick={logout}>Logout</button>
    </div>
  );
}

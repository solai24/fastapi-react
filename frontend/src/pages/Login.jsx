import API from "../api/axios";
import { useAuth } from "../auth/AuthContext";
import { useNavigate, Link } from "react-router-dom";

export default function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();

  const submit = async (e) => {
    e.preventDefault();

    try {
      const res = await API.post("/api/v1/auth/login", {
        email: e.target.email.value,
        password: e.target.password.value,
      });

      login(res.data.access_token);
      navigate("/dashboard");
    } catch {
      alert("Invalid credentials");
    }
  };

  return (
    <div className="login-container">
      <form onSubmit={submit}>
        <h2>Login</h2>
        <input name="email" required />
        <input name="password" type="password" required />
        <button>Login</button>
      </form>
      <p style={{ marginTop: "10px" }}>
        <Link to="/register">New User</Link>
      </p>
      <p style={{ marginTop: "10px" }}>
        <Link to="/forgot-password">Forgot password?</Link>
      </p>
      <button onClick={() => window.location.href = "http://localhost:8000/api/v1/auth/login/google"}>
        Login with Google
      </button>
    </div>
  );
}

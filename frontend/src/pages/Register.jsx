import API from "../api/axios";
import { useNavigate, Link } from "react-router-dom";

export default function Register() {
  const navigate = useNavigate();

  const submit = async (e) => {
    e.preventDefault();
    const data = {
      email: e.target.email.value,
      password: e.target.password.value,
    };

    try {
      await API.post("/api/v1/auth/register", data);
      alert("Registration successful");
      navigate("/login");
    } catch (err) {
      alert(err.response?.data?.detail || "Error");
    }
  };

  return (
    <div className="register-container">
      <form onSubmit={submit}>
        <h2>Register</h2>
        <input name="email" placeholder="Email" required />
        <input name="password" type="password" placeholder="Password" required />
        <button>Register</button>
      </form>
      <p style={{ marginTop: "10px" }}>
        <Link to="/login">Back</Link>
      </p>
    </div>

  );
}

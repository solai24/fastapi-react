import API from "../api/axios";
import { Link } from "react-router-dom";
export default function ForgotPassword() {
  const submit = async (e) => {
    e.preventDefault();

    try {
      await API.post("/api/v1/auth/forgot-password", {
        email: e.target.email.value,
      });
      alert("Reset link sent to email");
    } catch {
      alert("Email not found");
    }
  };

  return (
    <div className="forgot-container">
      <form onSubmit={submit}>
        <h2>Forgot Password</h2>
        <input name="email" placeholder="Email" required />
        <button>Send Reset Link</button>
      </form>
      <p style={{ marginTop: "10px" }}>
        <Link to="/login">Back</Link>
      </p>
    </div>
  );
}

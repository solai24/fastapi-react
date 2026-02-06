import API from "../api/axios";
import { useParams, useNavigate } from "react-router-dom";

export default function ResetPassword() {
  const { token } = useParams();
  const navigate = useNavigate();

  const submit = async (e) => {
    e.preventDefault();

    try {
      await API.post("/api/v1/auth/reset-password", {
        token,
        new_password: e.target.password.value,
      });
      alert("Password reset successful");
      navigate("/login");
    } catch {
      alert("Invalid or expired token");
    }
  };

  return (
    <form onSubmit={submit}>
      <h2>Reset Password</h2>
      <input type="password" name="password" required />
      <button>Reset</button>
    </form>
  );
}

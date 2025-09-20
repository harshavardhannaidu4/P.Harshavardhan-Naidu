import { useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";

export default function Login() {
  const [username, setUsername] = useState("");
  const navigate = useNavigate();

  const handleLogin = async () => {
    try {
      const res = await axios.post("http://localhost:5000/login", { username });
      navigate(`/dashboard/${res.data.role}`);
    } catch {
      alert("User not found. Try: admin, investor, advisor, analyst");
    }
  };

  return (
    <div className="flex h-screen items-center justify-center bg-gray-100">
      <div className="bg-white shadow-lg rounded-xl p-8 w-96 text-center">
        <h2 className="text-2xl font-bold text-blue-600 mb-2">Mutual Fund Dashboard</h2>
        <p className="text-gray-500 mb-6">Login with your username</p>

        <input
          value={username}
          onChange={(e) => setUsername(e.target.value)}
          placeholder="e.g., admin, investor"
          className="w-full p-3 border rounded-lg mb-4 focus:ring-2 focus:ring-blue-400"
        />
        <button
          onClick={handleLogin}
          className="w-full bg-blue-600 text-white p-3 rounded-lg hover:bg-blue-700"
        >
          Login
        </button>
        <p className="text-xs text-gray-400 mt-3">Hint: admin, investor, advisor, analyst</p>
      </div>
    </div>
  );
}

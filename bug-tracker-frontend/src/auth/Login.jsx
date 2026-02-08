import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { login } from "../api/auth";

const Login = () => {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const data = await login(username, password);
      localStorage.setItem("access_token", data.access_token);
      navigate("/dashboard");
    } catch (err) {
      console.error("LOGIN FAILED:", err);
      alert("Invalid credentials");
    }
  };

  return (
    <div className="flex justify-center items-center h-screen">
      <form onSubmit={handleSubmit} className="bg-white p-8 rounded shadow w-96 flex flex-col gap-4">
        <h1 className="text-xl font-bold text-center">Login</h1>
        <input value={username} onChange={(e) => setUsername(e.target.value)} placeholder="Username" required className="border p-2 rounded"/>
        <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} placeholder="Password" required className="border p-2 rounded"/>
        <button className="bg-blue-500 text-white p-2 rounded">Login</button>
        <p className="text-sm text-center">
        Don’t have an account?{" "}
        <span
          onClick={() => navigate("/register")}
          className="text-blue-600 cursor-pointer hover:underline"
        >
          Register
        </span>
      </p>
      </form>
    </div>
  );
};

export default Login;
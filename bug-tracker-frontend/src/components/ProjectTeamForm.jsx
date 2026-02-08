import React, { useState, useEffect } from "react";
import api from "../api/axios";

const roles = ["ADMIN", "DEV", "VIEWER"];

const ProjectTeamForm = ({ projectId, onClose }) => {
  const [username, setUsername] = useState("");
  const [role, setRole] = useState("DEV");
  const [members, setMembers] = useState([]);
  const [loading, setLoading] = useState(false);

  /* -------- FETCH MEMBERS -------- */
  useEffect(() => {
    if (!projectId) return;

    const fetchMembers = async () => {
      try {
        const res = await api.get(`/projects/${projectId}/members/`);
        setMembers(res.data);
      } catch (err) {
        console.error(err.response?.data || err.message);
        alert("Failed to fetch project members");
      }
    };

    fetchMembers();
  }, [projectId]);

  /* -------- ADD MEMBER -------- */
  const handleAdd = async () => {
    if (!username.trim()) return;

    setLoading(true);
    try {
      // 1️⃣ find user
      const userRes = await api.get(`/users/by-username/${username}`);
      const userId = userRes.data.id;

      // 2️⃣ add to project (TRAILING SLASH!)
      const res = await api.post(
        `/projects/${projectId}/members/`,
        {
          user_id: userId,
          role: role,
        }
      );

      setMembers((prev) => [...prev, res.data]);
      setUsername("");
    } catch (err) {
      console.error(err.response?.data || err.message);
      alert("Failed to add member");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white p-6 rounded shadow w-96 flex flex-col gap-4">
      <h2 className="font-bold text-lg">Manage Project Team</h2>

      <div className="flex gap-2">
        <input
          value={username}
          onChange={(e) => setUsername(e.target.value)}
          placeholder="Username"
          className="border px-2 py-1 rounded flex-1"
        />

        <select
          value={role}
          onChange={(e) => setRole(e.target.value)}
          className="border px-2 py-1 rounded"
        >
          {roles.map((r) => (
            <option key={r} value={r}>{r}</option>
          ))}
        </select>

        <button
          onClick={handleAdd}
          disabled={loading}
          className="bg-green-600 text-white px-3 rounded"
        >
          {loading ? "Adding..." : "Add"}
        </button>
      </div>

      <div className="border-t pt-2 max-h-48 overflow-y-auto">
        <h3 className="font-semibold mb-1">Members</h3>

        {members.length === 0 && (
          <p className="text-sm text-gray-500">No members yet</p>
        )}

        {members.map((m) => (
          <div key={m.user_id} className="flex justify-between text-sm border-b py-1">
            <span>{m.user.username}</span>
            <span className="text-gray-500">{m.role}</span>
          </div>
        ))}
      </div>

      <div className="flex justify-end">
        <button onClick={onClose} className="border px-3 py-1 rounded">
          Cancel
        </button>
      </div>
    </div>
  );
};

export default ProjectTeamForm;
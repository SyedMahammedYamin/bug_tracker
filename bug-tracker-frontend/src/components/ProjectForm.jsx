import React, { useState } from "react";
import api from "../api/axios"; // make sure this is your axios instance with JWT

const ProjectForm = ({ onCreated, onClose }) => {
  const [name, setName] = useState("");
  const [desc, setDesc] = useState("");
  const [loading, setLoading] = useState(false);

  const handleCreate = async () => {
    if (!name.trim()) return;

    setLoading(true);
    try {
      // Use Axios instance
      const res = await api.post("/projects/", {
        name,
        description: desc,
      });

      onCreated(res.data); // add project to list
      onClose(); // close modal
    } catch (err) {
      console.error("Project creation failed:", err.response?.data || err.message);
      alert("Failed to create project. You are not authorized.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white p-6 rounded shadow w-96 flex flex-col gap-4">
      <h2 className="font-bold text-lg">Create Project</h2>
      <input
        value={name}
        onChange={(e) => setName(e.target.value)}
        placeholder="Project Name"
        className="border px-2 py-1 rounded"
      />
      <textarea
        value={desc}
        onChange={(e) => setDesc(e.target.value)}
        placeholder="Description"
        className="border px-2 py-1 rounded"
      />
      <div className="flex justify-end gap-2">
        <button
          onClick={onClose}
          className="px-3 py-1 rounded border border-gray-400"
        >
          Cancel
        </button>
        <button
          onClick={handleCreate}
          disabled={loading}
          className="bg-blue-600 text-white px-3 py-1 rounded"
        >
          {loading ? "Creating..." : "Create"}
        </button>
      </div>
    </div>
  );
};

export default ProjectForm;
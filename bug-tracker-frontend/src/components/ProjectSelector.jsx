import React from "react";

const ProjectSelector = ({ projects, activeProjectId, onChange }) => {
  return (
    <select
      value={activeProjectId}
      onChange={(e) => onChange(Number(e.target.value))}
      className="border p-2 rounded"
    >
      {projects.map((p) => (
        <option key={p.id} value={p.id}>
          {p.name}
        </option>
      ))}
    </select>
  );
};

export default ProjectSelector;

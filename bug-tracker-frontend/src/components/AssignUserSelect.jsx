import { useEffect, useState } from "react";
import { fetchMembers } from "../api/members";
import { assignTicket } from "../api/tickets";

const AssignUserSelect = ({ ticketId, projectId, currentAssignee }) => {
  const [members, setMembers] = useState([]);

  useEffect(() => {
    fetchMembers(projectId).then(setMembers);
  }, [projectId]);

  const handleChange = (e) => {
    const value = e.target.value;
    assignTicket(ticketId, value ? Number(value) : null);
  };
  return (
    <select
      value={currentAssignee ?? ""}
      onChange={handleChange}
      className="border text-xs p-1 rounded mt-1"
    >
      <option value="">Unassigned</option>

      {members.map((m) => (
        <option key={m.user_id} value={m.user_id}>
          {m.user?.username || `User #${m.user_id}`}
        </option>
      ))}
    </select>
  );
};
export default AssignUserSelect;
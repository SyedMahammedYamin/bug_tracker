import React from "react";
import { useSortable } from "@dnd-kit/sortable";
import { CSS } from "@dnd-kit/utilities";
import AssignUserSelect from "./AssignUserSelect";
const TicketCard = ({ ticket, onOpenComments }) => {
  const {
    attributes,
    listeners,
    setNodeRef,
    transform,
    transition,
  } = useSortable({ id: ticket.id });

  const style = {
    transform: CSS.Transform.toString(transform),
    transition,
  };

  return (
    <div
      ref={setNodeRef}
      style={style}
      className="bg-gray-100 p-3 rounded mb-2"
    >
      {/* 👇 DRAG HANDLE ONLY */}
      <div
        {...attributes}
        {...listeners}
        className="cursor-grab active:cursor-grabbing"
      >
        <h3 className="font-semibold">{ticket.title}</h3>
        <p className="text-sm text-gray-600">{ticket.description}</p>
      </div>
      {/* ✅ ASSIGN DROPDOWN */}
      <AssignUserSelect
        ticketId={ticket.id}
        projectId={ticket.project_id}
        currentAssignee={ticket.assigned_to}
      />
      {/* 👇 NOT DRAGGABLE */}
      <button
        type="button"
        onClick={(e) => {
          e.stopPropagation();
          onOpenComments(ticket.id);
        }}
        className="mt-2 text-xs text-blue-600 hover:underline"
      >
        💬 Comments
      </button>
    </div>
  );
};

export default TicketCard;

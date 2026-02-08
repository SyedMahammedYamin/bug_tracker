import React, { useEffect, useState } from "react";
import api from "../api/axios";
import { fetchProjects } from "../api/projects";
import TicketCard from "../components/TicketCard";
import CreateTicketModal from "../components/CreateTicketModal";
import ProjectSelector from "../components/ProjectSelector";
import CommentsPanel from "../components/CommentsPanel";
import { DndContext } from "@dnd-kit/core";
import { SortableContext, verticalListSortingStrategy } from "@dnd-kit/sortable";
import { useDroppable } from "@dnd-kit/core";
import ProjectForm from "../components/ProjectForm";
import ProjectTeamForm from "../components/ProjectTeamForm";
const COLUMNS = ["TODO", "IN_PROGRESS", "REVIEW", "DONE"];

/* ---------- Column ---------- */
const Column = ({ column, tickets, onOpenComments}) => {
  const { setNodeRef } = useDroppable({ id: column });

  return (
    <div ref={setNodeRef} className="bg-white p-4 rounded w-80 min-h-[300px]">
      <h2 className="font-bold mb-3">{column}</h2>

      <SortableContext
        items={tickets.map((t) => t.id)}
        strategy={verticalListSortingStrategy}
      >
        {tickets.map((ticket) => (
            <TicketCard
              key={ticket.id}
              ticket={ticket}
              onOpenComments={onOpenComments}
            />
        ))}
      </SortableContext>
    </div>
  );
};

/* ---------- Dashboard ---------- */
const Dashboard = () => {
  const [projects, setProjects] = useState([]);
  const [tickets, setTickets] = useState([]);
  const [modalOpen, setModalOpen] = useState(false);
  const [activeTicketId, setActiveTicketId] = useState(null);
  const [activeProjectId, setActiveProjectId] = useState(
    Number(localStorage.getItem("active_project")) || null
  );
  const [projectModalOpen, setProjectModalOpen] = useState(false);
  const [teamModalOpen, setTeamModalOpen] = useState(false);
  /* ---------- Fetch Projects ---------- */
useEffect(() => {
  const loadProjects = async () => {
    const data = await fetchProjects();
    setProjects(data);

    if (!Number(localStorage.getItem("active_project")) && data.length > 0) {
      setActiveProjectId(data[0].id);
      localStorage.setItem("active_project", data[0].id);
    }
  };

  loadProjects();
}, []);
  /* ---------- Fetch Tickets ---------- */
  useEffect(() => {
    if (!activeProjectId) return;

    const fetchTickets = async () => {
      const res = await api.get(`/tickets/project/${activeProjectId}`);
      setTickets(res.data || []);
    };

    fetchTickets();
  }, [activeProjectId]);

  /* ---------- Drag End ---------- */
  const handleDragEnd = async ({ active, over }) => {
    if (!over) return;

    const ticketId = active.id;
    const newStatus = over.id;

    const ticket = tickets.find((t) => t.id === ticketId);
    if (!ticket || ticket.status === newStatus) return;

    await api.patch(`/tickets/${ticketId}/status`, { status: newStatus });

    setTickets((prev) =>
      prev.map((t) =>
        t.id === ticketId ? { ...t, status: newStatus } : t
      )
    );
  };

  return (
    <div className="p-6 bg-gray-100 h-screen">
      {/* Header */}
      <div className="flex justify-between items-center mb-4">
        <ProjectSelector
          projects={projects}
          activeProjectId={activeProjectId}
          onChange={(id) => {
            setActiveProjectId(id);
            localStorage.setItem("active_project", id);
          }}
        />

        <button
          onClick={() => setModalOpen(true)}
          className="bg-blue-600 text-white px-4 py-2 rounded"
        >
          + New Ticket
        </button>
      </div>

      {/* Modal */}
      <CreateTicketModal
        isOpen={modalOpen}
        onClose={() => setModalOpen(false)}
        onTicketCreated={(t) => setTickets((prev) => [...prev, t])}
        projectId={activeProjectId}
      />

      <button
          onClick={() => setProjectModalOpen(true)}
          className="bg-purple-600 text-white px-3 py-1 rounded"
        >
          + New Project
        </button>

        <button
          onClick={() => setTeamModalOpen(true)}
          className="bg-orange-600 text-white px-3 py-1 rounded ml-2"
        >
          Manage Team
        </button>

      {/* Board */}
      <DndContext onDragEnd={handleDragEnd}>
        <div className="flex gap-4">
          {COLUMNS.map((col) => (
            <Column
              key={col}
              column={col}
              tickets={tickets.filter((t) => t.status === col)}
              onOpenComments={setActiveTicketId}
            />
          ))}
        </div>
      </DndContext>
        {activeTicketId && (
          <CommentsPanel
            ticketId={activeTicketId}
            onClose={() => setActiveTicketId(null)}
          />
        )}

        {/* Render Modals */}
        {projectModalOpen && (
          <div className="fixed inset-0 bg-black/40 flex items-center justify-center z-50">
            <ProjectForm
              onCreated={(proj) => {
                setProjects((prev) => [...prev, proj]);
              }}
              onClose={() => setProjectModalOpen(false)}
            />
          </div>
        )}

        {teamModalOpen && activeProjectId && (
          <div className="fixed inset-0 bg-black/40 flex items-center justify-center z-50">
            <ProjectTeamForm
              projectId={activeProjectId}
              onClose={() => setTeamModalOpen(false)}
            />
          </div>
        )}
    </div>
  );
};

export default Dashboard;

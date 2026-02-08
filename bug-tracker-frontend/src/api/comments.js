import api from "./axios";

export const fetchComments = async (ticketId) => {
  const res = await api.get(`/tickets/${ticketId}/comments`);
  return res.data;
};

export const addComment = async (ticketId, content, parent_id = null) => {
  const res = await api.post(`/tickets/${ticketId}/comments`, {
    content,
    parent_id,
  });
  return res.data;
};

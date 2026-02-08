import api from "./axios";

export const assignTicket = async (ticketId, userId) => {
  const res = await api.patch(`/tickets/${ticketId}/assign`, null, {
    params: { user_id: userId },
  });
  return res.data;
};

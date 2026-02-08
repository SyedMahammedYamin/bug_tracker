import api from "./axios";

export const fetchAttachments = async (ticketId) => {
  const res = await api.get(`/tickets/${ticketId}/attachments`);
  return res.data;
};

export const uploadAttachment = async (ticketId, file) => {
  const formData = new FormData();
  formData.append("file", file);

  const res = await api.post(
    `/tickets/${ticketId}/attachments`,
    formData,
    {
      headers: {
        "Content-Type": "multipart/form-data",
      },
    }
  );

  return res.data;
};

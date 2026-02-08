import React, { useEffect, useState } from "react";
import { fetchAttachments, uploadAttachment } from "../api/attachments";

const BASE_URL = "http://127.0.0.1:8000";

const AttachmentsPanel = ({ ticketId }) => {
  const [attachments, setAttachments] = useState([]);
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  /* ---------- Load Attachments ---------- */
  useEffect(() => {
    fetchAttachments(ticketId)
      .then(setAttachments)
      .catch(() => setAttachments([]));
  }, [ticketId]);

  /* ---------- Upload ---------- */
  const handleUpload = async () => {
    if (!file) return alert("Select a file");

    setLoading(true);
    try {
      const res = await uploadAttachment(ticketId, file);

      // ✅ backend already returns correct public path
      setAttachments((prev) => [
        ...prev,
        { file_path: res.file_path }
      ]);

      setFile(null);
    } catch (e) {
      alert("Upload failed");
    } finally {
      setLoading(false);
    }
  };

  /* ---------- Open File ---------- */
  const openFile = (path) => {
    window.open(`${BASE_URL}${path}`, "_blank");
  };

  return (
    <div className="mt-4 border-t pt-3">
      <h3 className="font-semibold mb-2">📎 Attachments</h3>

      <input type="file" onChange={(e) => setFile(e.target.files[0])} />

      <button
        onClick={handleUpload}
        disabled={loading}
        className="ml-2 px-3 py-1 bg-blue-600 text-white rounded"
      >
        {loading ? "Uploading..." : "Upload"}
      </button>

      <ul className="mt-3 space-y-2">
        {attachments.map((a, i) => (
          <li
            key={i}
            className="flex justify-between items-center bg-gray-50 p-2 rounded"
          >
            <span className="text-sm truncate">
              {a.file_path.split("/").pop()}
            </span>

            <button
              onClick={() => openFile(a.file_path)}
              className="text-blue-600 text-sm hover:underline"
            >
              View
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
};

export default AttachmentsPanel;

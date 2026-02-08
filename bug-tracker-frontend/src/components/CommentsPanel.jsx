import React, { useEffect, useState } from "react";
import { fetchComments, addComment } from "../api/comments";
import CommentItem from "./CommentItem";
import AttachmentsPanel from "./AttachmentsPanel";

import api from "../api/axios";

const CommentsPanel = ({ ticketId, onClose }) => {
  const [comments, setComments] = useState([]);
  const [text, setText] = useState("");

  useEffect(() => {
    fetchComments(ticketId).then(setComments);
  }, [ticketId]);

  const handleAdd = async () => {
    if (!text.trim()) return;

    const newComment = await addComment(ticketId, text);
    setComments((prev) => [...prev, newComment]);
    setText("");
  };

  /* 🔹 Build threaded tree */
  const buildCommentTree = (comments) => {
    const map = {};
    const roots = [];

    comments.forEach((c) => {
      map[c.id] = { ...c, replies: [] };
    });

    comments.forEach((c) => {
      if (c.parent_id && map[c.parent_id]) {
        map[c.parent_id].replies.push(map[c.id]);
      } else {
        roots.push(map[c.id]);
      }
    });

    return roots;
  };

  return (
    <div className="fixed right-0 top-0 w-96 h-full bg-white shadow-lg p-4 flex flex-col">
      {/* Header */}
      <div className="flex justify-between items-center mb-2">
        <h2 className="font-bold">Comments</h2>
        <button onClick={onClose}>✖</button>
      </div>

      {/* Comments */}
      <div className="space-y-2 overflow-y-auto flex-1">
        {buildCommentTree(comments).map((comment) => (
          <CommentItem
            key={comment.id}
            comment={comment}
            replies={comment.replies}
            onReply={async (text, parentId) => {
              const res = await api.post("/comments", {
                ticket_id: ticketId,
                content: text,
                parent_id: parentId,
              });

              setComments((prev) => [...prev, res.data]);
            }}
          />
        ))}
      </div>

      {/* Add Comment */}
      <div className="mt-3 flex gap-2">
        <input
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Write a comment…"
          className="border p-2 flex-1 rounded"
        />
        <button
          onClick={handleAdd}
          className="bg-blue-600 text-white px-3 rounded"
        >
          Send
        </button>
      </div>
      {/* Attachments */}
    <AttachmentsPanel ticketId={ticketId} />
    </div>
  );
};

export default CommentsPanel;
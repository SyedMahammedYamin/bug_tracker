import React, { useState } from "react";

const CommentItem = ({ comment, replies = [], onReply, level = 0 }) => {
  const [showReply, setShowReply] = useState(false);
  const [replyText, setReplyText] = useState("");

  const handleReply = () => {
    if (!replyText.trim()) return;
    onReply(replyText, comment.id);
    setReplyText("");
    setShowReply(false);
  };

  return (
    <div style={{ marginLeft: level * 20 }} className="mb-3">
      <div className="bg-gray-50 p-3 rounded border">
        <p className="text-sm text-gray-800">{comment.content}</p>
        <p className="text-xs text-gray-400 mt-1">
          by {comment.user?.name || "User"}
        </p>

        <button
          onClick={() => setShowReply(!showReply)}
          className="text-xs text-blue-600 mt-2"
        >
          Reply
        </button>

        {showReply && (
          <div className="mt-2">
            <textarea
              value={replyText}
              onChange={(e) => setReplyText(e.target.value)}
              className="w-full border rounded p-1 text-sm"
              rows={2}
              placeholder="Write a reply..."
            />
            <button
              onClick={handleReply}
              className="text-xs bg-blue-600 text-white px-2 py-1 rounded mt-1"
            >
              Post Reply
            </button>
          </div>
        )}
      </div>

      {/* Render Replies */}
      {replies.map((reply) => (
        <CommentItem
          key={reply.id}
          comment={reply}
          replies={reply.replies || []}
          onReply={onReply}
          level={level + 1}
        />
      ))}
    </div>
  );
};

export default CommentItem;
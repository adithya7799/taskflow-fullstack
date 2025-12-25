import { useEffect, useState } from "react";
import { getComments, addComment } from "../api/comments";

function Comments({ taskId }) {
  const [comments, setComments] = useState([]);
  const [text, setText] = useState("");

  const fetchComments = async () => {
    const res = await getComments(taskId);
    setComments(res.data);
  };

  const handleAdd = async (e) => {
    e.preventDefault();
    await addComment(taskId, { content: text });
    setText("");
    fetchComments();
  };

  useEffect(() => {
    fetchComments();
  }, [taskId]);

  return (
    <div className="comment">
      <form onSubmit={handleAdd}>
        <input
          placeholder="Comment..."
          value={text}
          onChange={(e) => setText(e.target.value)}
        />
        <button>Add</button>
      </form>

      {comments.map(c => (
        <div key={c.id}>• {c.content}</div>
      ))}
    </div>
  );
}

export default Comments;

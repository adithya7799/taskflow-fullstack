import api from "./axios";

export const getComments = (taskId) => {
  return api.get(`tasks/${taskId}/comments/`);
};

export const addComment = (taskId, data) => {
  return api.post(`tasks/${taskId}/comments/`, data);
};

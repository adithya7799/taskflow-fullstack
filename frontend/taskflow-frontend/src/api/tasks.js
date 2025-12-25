import api from "./axios";

export const getTasks = (projectId) => {
  return api.get(`projects/${projectId}/tasks/`);
};

export const createTask = (projectId, data) => {
  return api.post(`projects/${projectId}/tasks/`, data);
};

export const deleteTask = (taskId) => {
  return api.delete(`tasks/${taskId}/`);
};

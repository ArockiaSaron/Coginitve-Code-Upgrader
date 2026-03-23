import api from "@/lib/api";

export const getProjectMetrics = async (projectId: string) => {
  const response = await api.get(`/dashboard/project/${projectId}`);
  return response.data;
};
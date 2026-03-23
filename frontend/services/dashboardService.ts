import api from "@/lib/api";

export const getDashboardData = async () => {
  const response = await api.get("/dashboard/global");
  return response.data;
};
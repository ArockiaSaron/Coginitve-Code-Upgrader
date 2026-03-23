import api from "@/lib/api";

export const uploadProject = async (name: string, file: File) => {
  const formData = new FormData();
  formData.append("file", file);

  const res = await api.post(`/upload/project/${name}`, formData, {
    headers: {
      "Content-Type": "multipart/form-data",
    },
  });

  return res.data;
};
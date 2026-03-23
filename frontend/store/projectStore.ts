import { create } from "zustand";

type ProjectState = {
  projectId: string | null;
  setProject: (id: string) => void;   // ✅ unified name
  clearProject: () => void;
};

export const useProjectStore = create<ProjectState>((set) => ({
  projectId: null,

  setProject: (id) => set({ projectId: id }),  // ✅ FIXED

  clearProject: () => set({ projectId: null }),
}));
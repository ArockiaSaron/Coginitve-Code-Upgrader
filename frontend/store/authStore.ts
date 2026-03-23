import { create } from "zustand";

type User = {
  id?: string;
  email?: string;   // ✅ FIXED
  name: string;
  role: string;
};

type AuthState = {
  user: User | null;
  token: string | null;

  setAuth: (user: User, token: string) => void;
  loadAuth: () => void;
  logout: () => void;
};

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  token: null,

  setAuth: (user, token) => {
    localStorage.setItem("user", JSON.stringify(user));
    localStorage.setItem("token", token);

    set({ user, token });
  },

  loadAuth: () => {
    const user = localStorage.getItem("user");
    const token = localStorage.getItem("token");

    if (user && token) {
      set({
        user: JSON.parse(user),
        token,
      });
    }
  },

  logout: () => {
    localStorage.removeItem("user");
    localStorage.removeItem("token");

    set({ user: null, token: null });
  },
}));
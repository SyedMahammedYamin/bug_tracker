import api from "./axios";

/* ---------- LOGIN  ---------- */
export const login = async (username, password) => {
  const formData = new URLSearchParams();
  formData.append("username", username);
  formData.append("password", password);

  const res = await api.post("/auth/login", formData, {
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
  });

  return res.data;
};

/* ---------- REGISTER ---------- */
export const register = async (username, email, password) => {
  const res = await api.post("/register", {
    username,
    email,
    password,
  });

  return res.data;
};

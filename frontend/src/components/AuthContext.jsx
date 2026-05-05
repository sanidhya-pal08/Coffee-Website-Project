import React, { createContext, useContext, useState, useEffect } from "react";
 
const AuthContext = createContext(null);
 
const API = "http://localhost:8000";
 
export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(() => localStorage.getItem("cafe_token"));
  const [loading, setLoading] = useState(true);
 
  useEffect(() => {
    if (token) {
      fetchMe();
    } else {
      setLoading(false);
    }
  }, [token]);
 
  const fetchMe = async () => {
    try {
      const res = await fetch(`${API}/auth/me`, {
        headers: { Authorization: `Bearer ${token}` },
      });
      if (res.ok) {
        const data = await res.json();
        setUser(data);
      } else {
        logout();
      }
    } catch {
      logout();
    } finally {
      setLoading(false);
    }
  };
 
  const login = async (email, password) => {
    const res = await fetch(`${API}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Login failed");
    localStorage.setItem("cafe_token", data.access_token);
    setToken(data.access_token);
    setUser({ name: data.name, email: data.email });
    return data;
  };
 
  const register = async (name, email, password) => {
    const res = await fetch(`${API}/auth/register`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, email, password }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Registration failed");
    localStorage.setItem("cafe_token", data.access_token);
    setToken(data.access_token);
    setUser({ name: data.name, email: data.email });
    return data;
  };
 
  const logout = () => {
    localStorage.removeItem("cafe_token");
    setToken(null);
    setUser(null);
  };
 
  const authFetch = async (url, options = {}) => {
    return fetch(`${API}${url}`, {
      ...options,
      headers: {
        ...options.headers,
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
      },
    });
  };
 
  return (
    <AuthContext.Provider value={{ user, token, login, register, logout, authFetch, loading }}>
      {children}
    </AuthContext.Provider>
  );
};
 
export const useAuth = () => useContext(AuthContext);
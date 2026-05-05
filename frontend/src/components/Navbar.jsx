import React, { useState, useEffect } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "./AuthContext";
import { useCart } from "./CartContext";
import "./Navbar.css";

const Navbar = () => {
  const { user, logout } = useAuth();
  const { count, setIsOpen } = useCart();
  const navigate = useNavigate();
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 20);
    window.addEventListener("scroll", onScroll);
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  const handleLogout = () => {
    logout();
    navigate("/");
  };

  return (
    <nav className={`navbar ${scrolled ? "scrolled" : ""}`}>
      <Link to="/" className="navbar__logo">
        <span className="navbar__logo-main">Brewed Haven</span>
        <span className="navbar__logo-sub">Est. 2018 · Specialty Coffee</span>
      </Link>

      <div className="navbar__nav">
        <Link to="/" className="navbar__link">Home</Link>
        <Link to="/menu" className="navbar__link">Menu</Link>
        {user && <Link to="/orders" className="navbar__link">Orders</Link>}
      </div>

      <div className="navbar__actions">
        <button className="navbar__cart-btn" onClick={() => setIsOpen(true)}>
          🛒
          {count > 0 && <span className="navbar__cart-badge">{count}</span>}
        </button>

        {user ? (
          <div className="navbar__user">
            <span className="navbar__user-name">Hi, {user.name?.split(" ")[0]}</span>
            <button className="navbar__logout" onClick={handleLogout}>Sign out</button>
          </div>
        ) : (
          <Link to="/auth" className="btn-primary" style={{ padding: "9px 20px", fontSize: "0.75rem" }}>
            Sign In
          </Link>
        )}
      </div>
    </nav>
  );
};

export default Navbar;
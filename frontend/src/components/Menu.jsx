import React, { useState, useEffect } from "react";
import { useCart } from "./CartContext";
import "./Menupage.css";

const CATEGORIES = ["All", "Coffee", "Tea", "Food", "Pastry", "Dessert"];

const Menu = () => {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [activeCategory, setActiveCategory] = useState("All");
  const [added, setAdded] = useState({});
  const { addToCart, setIsOpen } = useCart();

  useEffect(() => {
    fetch("http://localhost:8000/menu")
      .then((r) => r.json())
      .then((data) => {
        setItems(data);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }, []);

  const filtered =
    activeCategory === "All"
      ? items
      : items.filter((i) => i.category === activeCategory);

  const handleAdd = (item) => {
    addToCart(item);
    setAdded((prev) => ({ ...prev, [item.id]: true }));
    setTimeout(() => setAdded((prev) => ({ ...prev, [item.id]: false })), 900);
  };

  return (
    <div className="menu-page">
      <div className="menu-hero">
        <h1>Our Menu</h1>
        <p>Crafted with care, served with warmth</p>
      </div>

      <div className="menu-filters">
        {CATEGORIES.map((cat) => (
          <button
            key={cat}
            className={`filter-btn ${activeCategory === cat ? "active" : ""}`}
            onClick={() => setActiveCategory(cat)}
          >
            {cat}
          </button>
        ))}
      </div>

      <div className="menu-content">
        {loading ? (
          <div className="menu-loading">
            <div className="spinner" />
            <span>Brewing the menu…</span>
          </div>
        ) : filtered.length === 0 ? (
          <div className="menu-empty">Nothing here yet — check back soon.</div>
        ) : (
          <div className="menu-grid">
            {filtered.map((item, i) => (
              <div
                key={item.id}
                className="menu-card"
                style={{ animationDelay: `${i * 0.05}s` }}
              >
                <div className="menu-card__emoji">{item.image_url}</div>
                <div className="menu-card__category">{item.category}</div>
                <div className="menu-card__name">{item.name}</div>
                <div className="menu-card__desc">{item.description}</div>
                <div className="menu-card__footer">
                  <span className="menu-card__price">${item.price.toFixed(2)}</span>
                  <button
                    className={`add-btn ${added[item.id] ? "added" : ""}`}
                    onClick={() => handleAdd(item)}
                    title="Add to cart"
                  >
                    {added[item.id] ? "✓" : "+"}
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default Menu;
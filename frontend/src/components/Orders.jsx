import React, { useState, useEffect } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "./AuthContext";
import "./CartandOrders.css";

const Orders = () => {
  const { authFetch, user } = useAuth();
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!user) return;
    authFetch("/orders")
      .then((r) => r.json())
      .then((data) => {
        setOrders(Array.isArray(data) ? data : []);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }, [user]);

  const formatDate = (str) => {
    const d = new Date(str);
    return d.toLocaleDateString("en-IN", {
      day: "numeric", month: "short", year: "numeric",
      hour: "2-digit", minute: "2-digit",
    });
  };

  return (
    <div className="orders-page">
      <div className="orders-hero">
        <h1>Your Orders</h1>
        <p>Every cup you've enjoyed with us</p>
      </div>

      <div className="orders-content">
        {loading ? (
          <div className="menu-loading">
            <div className="spinner" />
            <span>Fetching your orders…</span>
          </div>
        ) : orders.length === 0 ? (
          <div className="orders-empty">
            <div className="orders-empty__icon">📋</div>
            <p style={{ fontWeight: 500, marginBottom: 8 }}>No orders yet</p>
            <p style={{ fontSize: "0.875rem", color: "var(--latte)", marginBottom: 24 }}>
              Head to the menu and place your first order
            </p>
            <Link to="/menu" className="btn-primary">Browse Menu</Link>
          </div>
        ) : (
          orders.map((order, i) => (
            <div key={order.id} className="order-card" style={{ animationDelay: `${i * 0.08}s` }}>
              <div className="order-card__header">
                <span className="order-card__id">Order #{order.id}</span>
                <span className={`order-status ${order.status}`}>{order.status}</span>
              </div>

              <div className="order-items">
                {order.items.map((item, j) => (
                  <div key={j} className="order-item-row">
                    <span>{item.name} × {item.qty}</span>
                    <span>${(item.price * item.qty).toFixed(2)}</span>
                  </div>
                ))}
              </div>

              <div className="order-card__total">
                <span>Total</span>
                <span>${order.total.toFixed(2)}</span>
              </div>
              <div className="order-card__date">{formatDate(order.created_at)}</div>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default Orders;
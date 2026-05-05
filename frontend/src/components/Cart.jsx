import React, { useState } from "react";
import { useCart } from "./CartContext";
import { useAuth } from "./AuthContext";
import { useNavigate } from "react-router-dom";
import "./CartandOrders.css";

const Cart = () => {
  const { cart, removeFromCart, updateQty, clearCart, total, isOpen, setIsOpen } = useCart();
  const { user, authFetch } = useAuth();
  const navigate = useNavigate();
  const [placing, setPlacing] = useState(false);
  const [success, setSuccess] = useState(false);

  if (!isOpen) return null;

  const handleCheckout = async () => {
    if (!user) {
      setIsOpen(false);
      navigate("/auth");
      return;
    }
    setPlacing(true);
    try {
      const res = await authFetch("/orders", {
        method: "POST",
        body: JSON.stringify({
          items: cart.map((i) => ({ id: i.id, name: i.name, qty: i.qty, price: i.price })),
          total,
        }),
      });
      if (res.ok) {
        setSuccess(true);
        clearCart();
        setTimeout(() => {
          setSuccess(false);
          setIsOpen(false);
          navigate("/orders");
        }, 1800);
      }
    } catch (e) {
      console.error(e);
    } finally {
      setPlacing(false);
    }
  };

  return (
    <>
      <div className="cart-overlay" onClick={() => setIsOpen(false)} />
      <div className="cart-drawer">
        <div className="cart-header">
          <h2>Your Order</h2>
          <button className="cart-close" onClick={() => setIsOpen(false)}>✕</button>
        </div>

        <div className="cart-items">
          {cart.length === 0 ? (
            <div className="cart-empty">
              <div className="cart-empty__icon">☕</div>
              <p>Your cart is empty</p>
              <p style={{ fontSize: "0.8rem", opacity: 0.6 }}>Add something delicious</p>
            </div>
          ) : success ? (
            <div className="cart-empty" style={{ color: "var(--sage)" }}>
              <div className="cart-empty__icon">✓</div>
              <p style={{ fontWeight: 600 }}>Order placed!</p>
              <p style={{ fontSize: "0.8rem" }}>We'll have it ready soon</p>
            </div>
          ) : (
            cart.map((item) => (
              <div key={item.id} className="cart-item">
                <span className="cart-item__emoji">{item.image_url}</span>
                <div className="cart-item__info">
                  <div className="cart-item__name">{item.name}</div>
                  <div className="cart-item__price">
                    ${(item.price * item.qty).toFixed(2)}
                  </div>
                </div>
                <div className="cart-item__controls">
                  <button className="qty-btn" onClick={() => updateQty(item.id, item.qty - 1)}>−</button>
                  <span className="cart-item__qty">{item.qty}</span>
                  <button className="qty-btn" onClick={() => updateQty(item.id, item.qty + 1)}>+</button>
                </div>
              </div>
            ))
          )}
        </div>

        {cart.length > 0 && !success && (
          <div className="cart-footer">
            <div className="cart-total">
              <span>Total</span>
              <span className="cart-total__amount">${total.toFixed(2)}</span>
            </div>
            <button
              className="cart-checkout"
              onClick={handleCheckout}
              disabled={placing}
            >
              {placing ? "Placing Order…" : user ? "Place Order" : "Sign In to Order"}
            </button>
          </div>
        )}
      </div>
    </>
  );
};

export default Cart;
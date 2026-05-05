import React from "react";
import { Link } from "react-router-dom";
import "./Homepage.css";

const features = [
  { icon: "🫘", title: "Single-Origin Beans", desc: "We source ethically from farms in Ethiopia, Colombia, and Sumatra — each cup tells a story of its terroir." },
  { icon: "👨‍🍳", title: "Chef-Crafted Kitchen", desc: "Our kitchen team prepares everything fresh every morning. No reheated shortcuts, ever." },
  { icon: "🌿", title: "Seasonal & Local", desc: "Our menu shifts with the seasons, celebrating whatever is at its peak from local producers." },
];

const Home = () => {
  return (
    <main>
      {/* Hero */}
      <section className="hero">
        <div className="hero__left">
          <p className="hero__eyebrow">Welcome to Brewed Haven</p>
          <h1 className="hero__title">
            Every cup,
            <span className="hero__title-italic">a ritual.</span>
          </h1>
          <p className="hero__desc">
            A sanctuary for slow mornings, honest food, and coffee roasted with intention. Pull up a chair — you're home.
          </p>
          <div className="hero__cta">
            <Link to="/menu" className="btn-primary">Explore Menu</Link>
            <Link to="/auth" className="btn-outline">Join Us</Link>
          </div>
        </div>

        <div className="hero__right">
          <div className="hero__bg-pattern" />
          <div className="hero__illustration">☕</div>
          <div className="hero__badge">
            <span className="hero__badge-text">cups served daily</span>
            <span className="hero__badge-number">340+</span>
          </div>
        </div>
      </section>

      {/* Stats */}
      <section className="stats">
        <div className="stats__inner">
          {[
            { number: "6", label: "Years of craft" },
            { number: "12", label: "Menu items" },
            { number: "4", label: "Origins sourced" },
            { number: "★ 4.9", label: "Guest rating" },
          ].map((s) => (
            <div key={s.label} className="stat">
              <div className="stat__number">{s.number}</div>
              <div className="stat__label">{s.label}</div>
            </div>
          ))}
        </div>
      </section>

      {/* Featured */}
      <section className="featured">
        <div className="section-header">
          <span className="section-eyebrow">What we do best</span>
          <h2 className="section-title">Our Promise</h2>
          <div className="section-divider" />
        </div>
        <div className="featured__grid container">
          {features.map((f, i) => (
            <div key={i} className="featured__card" style={{ animationDelay: `${i * 0.1}s` }}>
              <span className="featured__icon">{f.icon}</span>
              <h3>{f.title}</h3>
              <p>{f.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Story */}
      <section className="story">
        <div className="story__inner container">
          <div className="story__visual">
            <div className="story__frame">🏡</div>
            <div className="story__accent" />
          </div>
          <div className="story__content">
            <span className="section-eyebrow">Our Story</span>
            <h2 className="section-title">Born from a love of slow mornings</h2>
            <blockquote className="story__quote">
              "Coffee is not just a drink — it's a pause, a breath, a conversation."
            </blockquote>
            <p className="story__text">
              Brewed Haven began in 2018 when founder Priya Sharma converted a century-old colonial bungalow into a café that felt like a living room. The idea was simple: create a space where people could slow down.
            </p>
            <p className="story__text">
              Every decision — from the handpicked furniture to the hand-ground beans — is guided by that founding intention. We're not in the business of fast coffee. We're in the business of good mornings.
            </p>
            <Link to="/menu" className="btn-primary" style={{ marginTop: "24px", display: "inline-flex" }}>
              See Our Menu →
            </Link>
          </div>
        </div>
      </section>

      {/* Hours CTA */}
      <section className="hours-cta">
        <h2>Come find us</h2>
        <p>We're open every day, rain or shine.</p>
        <div className="hours__grid">
          {[
            { day: "Mon – Fri", time: "7:00 – 10:00 pm" },
            { day: "Saturday", time: "8:00 – 11:00 pm" },
            { day: "Sunday", time: "8:00 – 9:00 pm" },
          ].map((h) => (
            <div key={h.day} className="hour-item">
              <div className="hour-item__day">{h.day}</div>
              <div className="hour-item__time">{h.time}</div>
            </div>
          ))}
        </div>
        <Link to="/menu" className="btn-primary">Order Now</Link>
      </section>
    </main>
  );
};

export default Home;
import { useState } from "react";
import "./App.css";

const events = [
  {
    id: 1,
    title: "National Hackathon 2026",
    category: "Technical",
    date: "December 15, 2026",
    venue: "Main Auditorium",
    description: "Build innovative solutions and compete with talented developers.",
    icon: "💻",
    seats: 120,
  },
  {
    id: 2,
    title: "Cultural Fest 2026",
    category: "Cultural",
    date: "December 20, 2026",
    venue: "College Grounds",
    description: "Celebrate music, dance and amazing student performances.",
    icon: "🎭",
    seats: 250,
  },
  {
    id: 3,
    title: "AI & ML Workshop",
    category: "Workshop",
    date: "December 25, 2026",
    venue: "Computer Lab",
    description: "Explore artificial intelligence and machine learning.",
    icon: "🤖",
    seats: 60,
  },
  {
    id: 4,
    title: "Web Development Bootcamp",
    category: "Technical",
    date: "January 05, 2027",
    venue: "Seminar Hall",
    description: "Learn modern web development through practical projects.",
    icon: "🌐",
    seats: 80,
  },
  {
    id: 5,
    title: "Photography Contest",
    category: "Creative",
    date: "January 10, 2027",
    venue: "Open Auditorium",
    description: "Showcase your photography talent and creativity.",
    icon: "📸",
    seats: 100,
  },
  {
    id: 6,
    title: "Sports Championship",
    category: "Sports",
    date: "January 15, 2027",
    venue: "College Sports Ground",
    description: "Celebrate sportsmanship with fellow students.",
    icon: "🏆",
    seats: 180,
  },
];

function App() {
  const [showAuth, setShowAuth] = useState(false);
  const [authMode, setAuthMode] = useState("login");
  const [showPassword, setShowPassword] = useState(false);
  const [student, setStudent] = useState(null);

  const openLogin = () => {
    setAuthMode("login");
    setShowAuth(true);
  };

  const openSignup = () => {
    setAuthMode("signup");
    setShowAuth(true);
  };

  const handleAuth = (e) => {
    e.preventDefault();

    alert(
      "Your form is ready! Real student authentication will be connected through FastAPI and MySQL in the next development stage."
    );
  };

  return (
    <div className="app">

      {/* NAVBAR */}
      <nav className="navbar">
        <a href="#" className="logo">
          🎓 Campus Connect
        </a>

        <div className="nav-links">
          <a href="#">Home</a>
          <a href="#events">Events</a>
          <a href="#categories">Categories</a>
          <a href="#about">About</a>
        </div>

        <div className="nav-buttons">
          <button className="login" onClick={openLogin}>
            Login
          </button>

          <button className="signup" onClick={openSignup}>
            Get Started
          </button>
        </div>
      </nav>

      {/* HERO */}
      <section className="hero">
        <span className="tag">
          ✨ Your Campus, Your Community
        </span>

        <h1>
          Discover Events.
          <br />
          Connect. <span>Experience.</span>
        </h1>

        <p>
          Explore exciting college events, workshops,
          hackathons and cultural activities.
          Your campus journey starts here!
        </p>

        <a href="#events" className="explore-link">
          Explore Events →
        </a>

        <div className="hero-stats">
          <div><h2>50+</h2><p>Campus Events</p></div>
          <div><h2>1000+</h2><p>Students</p></div>
          <div><h2>20+</h2><p>Event Organizers</p></div>
        </div>
      </section>

      {/* CATEGORIES */}
      <section className="categories" id="categories">
        <div className="section-heading">
          <span>EXPLORE BY INTEREST</span>
          <h2>Discover Your Passion</h2>
          <p>Find events that match your interests and talents.</p>
        </div>

        <div className="category-grid">
          {[
            ["💻", "Technical"],
            ["🎭", "Cultural"],
            ["📚", "Workshop"],
            ["🏆", "Sports"],
          ].map(([icon, name]) => (
            <div className="category-card" key={name}>
              <span>{icon}</span>
              <h3>{name}</h3>
            </div>
          ))}
        </div>
      </section>

      {/* EVENTS */}
      <section className="events" id="events">
        <div className="section-heading">
          <span>DON'T MISS OUT</span>
          <h2>Upcoming Events</h2>
          <p>Discover exciting opportunities happening on campus.</p>
        </div>

        <div className="event-grid">
          {events.map((event) => (
            <article className="event-card" key={event.id}>
              <div className="event-cover">
                <span className="event-icon">{event.icon}</span>
                <span className="event-category">{event.category}</span>
              </div>

              <div className="event-content">
                <h3>{event.title}</h3>
                <p className="event-description">{event.description}</p>

                <div className="event-info">
                  <span>📅 {event.date}</span>
                  <span>📍 {event.venue}</span>
                  <span>👥 {event.seats} seats available</span>
                </div>

                <button
                  className="register-button"
                  onClick={openLogin}
                >
                  Register Now →
                </button>
              </div>
            </article>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="cta">
        <h2>Make Your Campus Life Memorable!</h2>
        <p>
          Discover opportunities, meet new people
          and create unforgettable memories.
        </p>
        <button className="signup" onClick={openSignup}>
          Join Campus Connect →
        </button>
      </section>

      {/* FOOTER */}
      <footer id="about">
        <h2>🎓 Campus Connect</h2>
        <p>Connecting Students Through Experiences.</p>
        <div className="footer-bottom">
          © 2026 Campus Connect. All Rights Reserved.
        </div>
      </footer>

      {/* ANIMATED AUTHENTICATION MODAL */}
      {showAuth && (
        <div
          className="auth-overlay"
          onClick={() => setShowAuth(false)}
        >
          <div
            className="auth-container"
            onClick={(e) => e.stopPropagation()}
          >

            <button
              className="auth-close"
              onClick={() => setShowAuth(false)}
              aria-label="Close login"
            >
              ✕
            </button>

            {/* ANIMATED LEFT SIDE */}
            <div className="auth-visual">
              <div className="floating-shape shape-one">✦</div>
              <div className="floating-shape shape-two">✧</div>
              <div className="floating-shape shape-three">⭐</div>
              <div className="floating-shape shape-four">🎓</div>

              <div className="visual-content">
                <div className="orbit orbit-one"></div>
                <div className="orbit orbit-two"></div>

                <div className="student-illustration">
                  <div className="student-glow"></div>
                  <div className="student-avatar">👩🏻‍🎓</div>
                </div>

                <h2>
                  Your Campus.
                  <br />
                  Your <span>Story.</span>
                </h2>

                <p>
                  Every event is a new opportunity.
                  Every connection is a new beginning.
                </p>

                <div className="visual-dots">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>

                <div className="visual-caption">
                  ✨ Discover. Participate. Celebrate.
                </div>
              </div>
            </div>

            {/* LOGIN FORM */}
            <div className="auth-form-section">
              <div className="auth-brand">
                🎓 <span>Campus Connect</span>
              </div>

              <div className="auth-heading">
                <span className="welcome-label">
                  {authMode === "login"
                    ? "WELCOME BACK"
                    : "JOIN OUR COMMUNITY"}
                </span>

                <h2>
                  {authMode === "login"
                    ? "Hello, Student! 👋"
                    : "Create Account ✨"}
                </h2>

                <p>
                  {authMode === "login"
                    ? "Sign in to explore your campus world."
                    : "Start your campus journey with us."}
                </p>
              </div>

              <div className="auth-tabs">
                <button
                  className={authMode === "login" ? "active" : ""}
                  onClick={() => setAuthMode("login")}
                >
                  Student Login
                </button>

                <button
                  className={authMode === "signup" ? "active" : ""}
                  onClick={() => setAuthMode("signup")}
                >
                  Sign Up
                </button>
              </div>

              <form onSubmit={handleAuth} key={authMode}>

                {authMode === "signup" && (
                  <>
                    <label>Full Name</label>
                    <div className="input-wrapper">
                      <span>👤</span>
                      <input
                        type="text"
                        placeholder="Enter your full name"
                        required
                      />
                    </div>

                    <label>Department</label>
                    <div className="input-wrapper">
                      <span>🎓</span>
                      <select required defaultValue="">
                        <option value="" disabled>
                          Select your department
                        </option>
                        <option>CSE</option>
                        <option>ECE</option>
                        <option>EEE</option>
                        <option>IT</option>
                        <option>Mechanical</option>
                        <option>Civil</option>
                        <option>Other</option>
                      </select>
                    </div>
                  </>
                )}

                <label>College Email</label>
                <div className="input-wrapper">
                  <span>✉️</span>
                  <input
                    type="email"
                    placeholder="Enter your email address"
                    required
                  />
                </div>

                <label>Password</label>
                <div className="input-wrapper">
                  <span>🔒</span>
                  <input
                    type={showPassword ? "text" : "password"}
                    placeholder="Enter your password"
                    minLength="6"
                    required
                  />

                  <button
                    type="button"
                    className="password-toggle"
                    onClick={() => setShowPassword(!showPassword)}
                  >
                    {showPassword ? "Hide" : "Show"}
                  </button>
                </div>

                {authMode === "login" && (
                  <div className="auth-options">
                    <label className="remember">
                      <input type="checkbox" />
                      Remember me
                    </label>

                    <button
                      type="button"
                      className="forgot"
                      onClick={() =>
                        alert("Password recovery will be implemented with the backend.")
                      }
                    >
                      Forgot password?
                    </button>
                  </div>
                )}

                {authMode === "signup" && (
                  <>
                    <label>Year of Study</label>
                    <div className="input-wrapper">
                      <span>📚</span>
                      <select required defaultValue="">
                        <option value="" disabled>Select year</option>
                        <option>1st Year</option>
                        <option>2nd Year</option>
                        <option>3rd Year</option>
                        <option>4th Year</option>
                      </select>
                    </div>
                  </>
                )}

                <button className="auth-submit" type="submit">
                  {authMode === "login"
                    ? "Sign In to Campus Connect →"
                    : "Create My Account →"}
                </button>
              </form>

              <div className="auth-switch">
                {authMode === "login"
                  ? "New to Campus Connect?"
                  : "Already have an account?"}

                <button
                  onClick={() =>
                    setAuthMode(
                      authMode === "login" ? "signup" : "login"
                    )
                  }
                >
                  {authMode === "login" ? "Create account" : "Sign in"}
                </button>
              </div>

              <div className="auth-security">
                🔐 Your campus journey starts here.
              </div>
            </div>
          </div>
        </div>
      )}

    </div>
  );
}

export default App;
import { Link } from 'react-router-dom';

function LandingPage() {
  return (
    <div className="landing-shell">
      <nav className="landing-nav">
        <div className="brand">
          <div className="logo">HP</div>
          <span>Hostel Pro</span>
        </div>
        <div className="landing-links">
          <a href="#features">Features</a>
          <Link to="/login">Login</Link>
        </div>
      </nav>

      <section className="landing-hero">
        <div className="hero-copy">
          <p className="eyebrow">Premium hostel operations</p>
          <h1>Run your hostel from a sleek, modern control center.</h1>
          <p className="hero-text">Manage students, rooms, fees, complaints, and visitor access with a polished black-themed dashboard built for speed and clarity.</p>
          <div className="hero-actions">
            <Link to="/login" className="btn btn-primary">Open Dashboard</Link>
            <Link to="/admin" className="btn btn-secondary">View Admin Demo</Link>
          </div>
        </div>

        <div className="hero-panel">
          <div className="panel-card">
            <h3>Live Overview</h3>
            <p>248 residents • 81 occupied rooms • 5 visitors today</p>
          </div>
          <div className="panel-card accent">
            <h3>Fast Actions</h3>
            <p>Allocate rooms, collect fees, and resolve complaints in one place.</p>
          </div>
        </div>
      </section>

      <section id="features" className="landing-features">
        <div className="card feature-card">
          <h3>Smart Admin Dashboard</h3>
          <p>Track occupancy, income, and operational health with instant summaries.</p>
        </div>
        <div className="card feature-card">
          <h3>Student Portal</h3>
          <p>Give students a clean experience for room, fee, and complaint updates.</p>
        </div>
        <div className="card feature-card">
          <h3>Modern Black UI</h3>
          <p>Minimal, premium, and responsive for desktop, tablet, and mobile.</p>
        </div>
      </section>
    </div>
  );
}

export default LandingPage;

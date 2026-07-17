import { useState } from 'react';
import { useNavigate } from 'react-router-dom';

function LoginPage() {
  const [role, setRole] = useState('admin');
  const navigate = useNavigate();

  const handleLogin = (e) => {
    e.preventDefault();
    if (role === 'student') navigate('/student');
    else navigate('/admin');
  };

  return (
    <div className="login-shell">
      <div className="login-card">
        <div className="login-illustration">
          <div className="brand" style={{ color: '#fff', fontSize: '1.2rem' }}>
            <div className="logo">HP</div>
            <span>Hostel Pro</span>
          </div>
          <h1 className="hero-title">Welcome back!</h1>
          <p style={{ margin: 0, opacity: 0.95 }}>Securely manage hostel operations, student records, fees, and daily requests from one premium dashboard.</p>
          <div style={{ display: 'grid', gap: 8, marginTop: 10 }}>
            <div>• Smart admin controls</div>
            <div>• Live occupancy insights</div>
            <div>• Fast fee and complaints tracking</div>
          </div>
        </div>

        <div className="login-form">
          <h2 style={{ marginTop: 0 }}>Sign in</h2>
          <p className="muted">Choose your access level and continue</p>

          <div className="switch-row">
            <button type="button" className={`switch-pill ${role === 'admin' ? 'active' : ''}`} onClick={() => setRole('admin')}>Admin Login</button>
            <button type="button" className={`switch-pill ${role === 'student' ? 'active' : ''}`} onClick={() => setRole('student')}>Student Login</button>
          </div>

          <form onSubmit={handleLogin}>
            <input className="input" type="email" placeholder="Email address" defaultValue={role === 'student' ? 'student@hostelpro.com' : 'admin@hostelpro.com'} />
            <input className="input" type="password" placeholder="Password" defaultValue="password123" />
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 12 }}>
              <label style={{ fontSize: '0.95rem' }}><input type="checkbox" /> Remember me</label>
              <a href="#" className="muted">Forgot Password?</a>
            </div>
            <button className="btn btn-primary" type="submit" style={{ width: '100%' }}>Login</button>
          </form>
        </div>
      </div>
    </div>
  );
}

export default LoginPage;

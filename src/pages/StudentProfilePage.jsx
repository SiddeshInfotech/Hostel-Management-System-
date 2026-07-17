import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

function StudentProfilePage() {
  return (
    <div className="layout">
      <Sidebar role="student" />
      <main className="main">
        <Topbar title="My Profile" subtitle="Personal details" action={<button className="btn btn-secondary">Edit</button>} />
        <div className="content">
          <div className="card">
            <h3>Aisha Khan</h3>
            <p>Email: aisha@hostelpro.com</p>
            <p>Phone: +91 98765 43210</p>
            <p>Guardian: Mr. Khan</p>
          </div>
        </div>
      </main>
    </div>
  );
}

export default StudentProfilePage;

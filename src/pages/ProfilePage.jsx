import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

function ProfilePage() {
  return (
    <div className="layout">
      <Sidebar role="admin" />
      <main className="main">
        <Topbar title="Profile" subtitle="Admin profile access" action={<button className="btn btn-secondary">Edit</button>} />
        <div className="content">
          <div className="card">
            <h3>Admin Details</h3>
            <p>Name: Divya Sharma</p>
            <p>Email: divya@hostelpro.com</p>
            <p>Role: Super Admin</p>
          </div>
        </div>
      </main>
    </div>
  );
}

export default ProfilePage;

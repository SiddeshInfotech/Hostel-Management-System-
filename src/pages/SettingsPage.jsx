import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

function SettingsPage() {
  return (
    <div className="layout">
      <Sidebar role="admin" />
      <main className="main">
        <Topbar title="Settings" subtitle="Manage hostel preferences" action={<button className="btn btn-primary">Save</button>} />
        <div className="content">
          <div className="card">
            <h3>Hostel Information</h3>
            <p>Update hostel details, policies, and notification preferences.</p>
          </div>
        </div>
      </main>
    </div>
  );
}

export default SettingsPage;

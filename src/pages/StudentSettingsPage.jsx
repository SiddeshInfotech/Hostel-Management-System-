import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

function StudentSettingsPage() {
  return (
    <div className="layout">
      <Sidebar role="student" />
      <main className="main">
        <Topbar title="Settings" subtitle="Notification preferences" action={<button className="btn btn-primary">Save</button>} />
        <div className="content">
          <div className="card">
            <h3>Preferences</h3>
            <p>Update your password and notification settings.</p>
          </div>
        </div>
      </main>
    </div>
  );
}

export default StudentSettingsPage;

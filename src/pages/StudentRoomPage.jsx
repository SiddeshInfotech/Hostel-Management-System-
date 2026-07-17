import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

function StudentRoomPage() {
  return (
    <div className="layout">
      <Sidebar role="student" />
      <main className="main">
        <Topbar title="My Room" subtitle="Room details" action={<button className="btn btn-secondary">Request Change</button>} />
        <div className="content">
          <div className="card">
            <h3>Room B-112</h3>
            <p>Floor: 2nd Floor</p>
            <p>Roommates: 3</p>
            <p>Status: Active</p>
          </div>
        </div>
      </main>
    </div>
  );
}

export default StudentRoomPage;

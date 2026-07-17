import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

function StudentVisitorsPage() {
  return (
    <div className="layout">
      <Sidebar role="student" />
      <main className="main">
        <Topbar title="Visitor History" subtitle="Your guest visits" action={<button className="btn btn-secondary">View All</button>} />
        <div className="content">
          <div className="card">
            <h3>Recent Visitors</h3>
            <p>Father — 8:00 AM</p>
            <p>Friend — 6:30 PM</p>
          </div>
        </div>
      </main>
    </div>
  );
}

export default StudentVisitorsPage;

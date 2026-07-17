import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

function VisitorsPage() {
  return (
    <div className="layout">
      <Sidebar role="admin" />
      <main className="main">
        <Topbar title="Visitors" subtitle="Track hostel visitors" action={<button className="btn btn-primary">+ Check In</button>} />
        <div className="content">
          <div className="card">
            <h3>Visitor Today</h3>
            <p>Mr. Ravi Kumar — 10:30 AM</p>
            <p>Ms. Sneha Patel — 1:15 PM</p>
          </div>
        </div>
      </main>
    </div>
  );
}

export default VisitorsPage;

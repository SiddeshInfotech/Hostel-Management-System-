import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

function StudentComplaintPage() {
  return (
    <div className="layout">
      <Sidebar role="student" />
      <main className="main">
        <Topbar title="Raise Complaint" subtitle="Submit service requests" action={<button className="btn btn-primary">+ New</button>} />
        <div className="content">
          <div className="card">
            <h3>Complaint Form</h3>
            <p>Describe your concern and submit it to hostel administration.</p>
          </div>
        </div>
      </main>
    </div>
  );
}

export default StudentComplaintPage;

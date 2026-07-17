import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

function StudentFeesPage() {
  return (
    <div className="layout">
      <Sidebar role="student" />
      <main className="main">
        <Topbar title="My Fees" subtitle="Payment summary" action={<button className="btn btn-primary">Pay Now</button>} />
        <div className="content">
          <div className="card">
            <h3>Total Fees</h3>
            <p>₹24,000</p>
            <p>Paid: ₹18,000</p>
            <p>Pending: ₹6,000</p>
          </div>
        </div>
      </main>
    </div>
  );
}

export default StudentFeesPage;

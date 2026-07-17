import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

const fees = [
  { student: 'Riya Menon', amount: '₹6,000', status: 'Pending' },
  { student: 'Madhav Singh', amount: '₹12,000', status: 'Paid' },
  { student: 'Kavya Das', amount: '₹8,500', status: 'Overdue' },
];

function FeeManagementPage() {
  return (
    <div className="layout">
      <Sidebar role="admin" />
      <main className="main">
        <Topbar title="Fee Management" subtitle="Track hostel dues" action={<button className="btn btn-primary">Collect Fee</button>} />
        <div className="content">
          <div className="grid" style={{ gridTemplateColumns: 'repeat(3, minmax(0, 1fr))', marginBottom: 20 }}>
            <div className="card">
              <div className="muted">Pending Fees</div>
              <h3>₹18,500</h3>
            </div>
            <div className="card">
              <div className="muted">Paid Fees</div>
              <h3>₹84,000</h3>
            </div>
            <div className="card">
              <div className="muted">Overdue</div>
              <h3>4 Students</h3>
            </div>
          </div>

          <div className="card">
            <table className="table">
              <thead>
                <tr>
                  <th>Student</th>
                  <th>Amount</th>
                  <th>Status</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody>
                {fees.map((fee) => (
                  <tr key={fee.student}>
                    <td>{fee.student}</td>
                    <td>{fee.amount}</td>
                    <td><span className={`badge ${fee.status === 'Paid' ? 'success' : fee.status === 'Pending' ? 'warning' : 'danger'}`}>{fee.status}</span></td>
                    <td><button className="btn btn-secondary">Receipt</button></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </main>
    </div>
  );
}

export default FeeManagementPage;

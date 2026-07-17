import Sidebar from '../components/Sidebar';
import Topbar from '../components/Topbar';

const rooms = [
  { name: 'A-101', status: 'Occupied', floor: '1st' },
  { name: 'A-102', status: 'Available', floor: '1st' },
  { name: 'B-205', status: 'Maintenance', floor: '2nd' },
];

function RoomAllocationPage() {
  return (
    <div className="layout">
      <Sidebar role="admin" />
      <main className="main">
        <Topbar title="Room Allocation" subtitle="Manage room occupancy" action={<button className="btn btn-primary">Allocate Room</button>} />
        <div className="content">
          <div className="grid" style={{ gridTemplateColumns: 'repeat(3, minmax(0, 1fr))' }}>
            {rooms.map((room) => (
              <div className="card" key={room.name}>
                <h3>{room.name}</h3>
                <p>Floor: {room.floor}</p>
                <p>Status: <span className={`badge ${room.status === 'Available' ? 'success' : room.status === 'Occupied' ? 'warning' : 'danger'}`}>{room.status}</span></p>
              </div>
            ))}
          </div>
        </div>
      </main>
    </div>
  );
}

export default RoomAllocationPage;

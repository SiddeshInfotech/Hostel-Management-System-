import { NavLink } from 'react-router-dom';

const adminLinks = [
  { name: 'Dashboard', path: '/admin' },
  { name: 'Student Management', path: '/admin/students' },
  { name: 'Room Allocation', path: '/admin/rooms' },
  { name: 'Fee Management', path: '/admin/fees' },
  { name: 'Complaints', path: '/admin/complaints' },
  { name: 'Visitors', path: '/admin/visitors' },
  { name: 'Reports', path: '/admin/reports' },
  { name: 'Settings', path: '/admin/settings' },
  { name: 'Profile', path: '/admin/profile' },
  { name: 'Logout', path: '/' },
];

const studentLinks = [
  { name: 'Dashboard', path: '/student' },
  { name: 'My Room', path: '/student/room' },
  { name: 'My Fees', path: '/student/fees' },
  { name: 'Raise Complaint', path: '/student/complaints' },
  { name: 'Visitor History', path: '/student/visitors' },
  { name: 'My Profile', path: '/student/profile' },
  { name: 'Settings', path: '/student/settings' },
  { name: 'Logout', path: '/' },
];

function Sidebar({ role = 'admin' }) {
  const links = role === 'student' ? studentLinks : adminLinks;
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="logo">HP</div>
        <span>Hostel Pro</span>
      </div>
      <nav className="nav-list">
        {links.map((link) => (
          <NavLink key={link.name} to={link.path} className={({ isActive }) => `nav-item ${isActive ? 'active' : ''}`}>
            <span>{link.name}</span>
          </NavLink>
        ))}
      </nav>
    </aside>
  );
}

export default Sidebar;

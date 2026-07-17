import { Routes, Route, Navigate } from 'react-router-dom';
import LandingPage from './pages/LandingPage';
import LoginPage from './pages/LoginPage';
import AdminDashboard from './pages/AdminDashboard';
import StudentDashboard from './pages/StudentDashboard';
import StudentManagementPage from './pages/StudentManagementPage';
import RoomAllocationPage from './pages/RoomAllocationPage';
import FeeManagementPage from './pages/FeeManagementPage';
import ComplaintPage from './pages/ComplaintPage';
import ReportsPage from './pages/ReportsPage';
import SettingsPage from './pages/SettingsPage';
import ProfilePage from './pages/ProfilePage';
import StudentRoomPage from './pages/StudentRoomPage';
import StudentFeesPage from './pages/StudentFeesPage';
import StudentComplaintPage from './pages/StudentComplaintPage';
import StudentProfilePage from './pages/StudentProfilePage';
import StudentSettingsPage from './pages/StudentSettingsPage';
import VisitorsPage from './pages/VisitorsPage';
import StudentVisitorsPage from './pages/StudentVisitorsPage';

function App() {
  return (
    <Routes>
      <Route path="/" element={<LandingPage />} />
      <Route path="/login" element={<LoginPage />} />
      <Route path="/admin" element={<AdminDashboard />} />
      <Route path="/admin/students" element={<StudentManagementPage />} />
      <Route path="/admin/rooms" element={<RoomAllocationPage />} />
      <Route path="/admin/fees" element={<FeeManagementPage />} />
      <Route path="/admin/complaints" element={<ComplaintPage />} />
      <Route path="/admin/visitors" element={<VisitorsPage />} />
      <Route path="/admin/reports" element={<ReportsPage />} />
      <Route path="/admin/settings" element={<SettingsPage />} />
      <Route path="/admin/profile" element={<ProfilePage />} />
      <Route path="/student" element={<StudentDashboard />} />
      <Route path="/student/room" element={<StudentRoomPage />} />
      <Route path="/student/fees" element={<StudentFeesPage />} />
      <Route path="/student/complaints" element={<StudentComplaintPage />} />
      <Route path="/student/visitors" element={<StudentVisitorsPage />} />
      <Route path="/student/profile" element={<StudentProfilePage />} />
      <Route path="/student/settings" element={<StudentSettingsPage />} />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

export default App;

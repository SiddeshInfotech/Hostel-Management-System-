function StatCard({ title, value, hint, accent = 'indigo' }) {
  return (
    <div className="card stat-card">
      <div className="muted">{title}</div>
      <h3>{value}</h3>
      <div className={`badge ${accent === 'green' ? 'success' : accent === 'amber' ? 'warning' : accent === 'red' ? 'danger' : ''}`}>{hint}</div>
    </div>
  );
}

export default StatCard;

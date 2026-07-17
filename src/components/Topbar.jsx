function Topbar({ title, subtitle, action }) {
  return (
    <header className="topbar">
      <div>
        <h2 style={{ margin: 0 }}>{title}</h2>
        <div className="muted">{subtitle}</div>
      </div>
      <div>{action}</div>
    </header>
  );
}

export default Topbar;

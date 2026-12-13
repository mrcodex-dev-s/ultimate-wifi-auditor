
import {
  ShieldCheck,
  Wifi,
  Activity,
  FileText,
  Settings,
  LayoutDashboard,
} from "lucide-react";

const navigation = [
  { label: "Dashboard", icon: LayoutDashboard },
  { label: "Discovery", icon: Wifi },
  { label: "Security Analysis", icon: ShieldCheck },
  { label: "Monitoring", icon: Activity },
  { label: "Reports", icon: FileText },
  { label: "Settings", icon: Settings },
];

export default function Dashboard() {
  return (
    <main className="dashboard">
      <aside className="sidebar">
        <div className="brand">
          <ShieldCheck size={27} />
          <div>
            <h2>ULTIMATE</h2>
            <span>WiFi Auditor</span>
          </div>
        </div>

        <nav>
          {navigation.map((item) => {
            const Icon = item.icon;

            return (
              <div className="nav-item" key={item.label}>
                <Icon size={19} />
                <span>{item.label}</span>
              </div>
            );
          })}
        </nav>

        <div className="sidebar-footer">
          VERSION 0.1.0
        </div>
      </aside>

      <section className="main-content">
        <header className="topbar">
          <div>
            <h1>Dashboard</h1>
            <p>Wi-Fi Security Management Center</p>
          </div>

          <span className="status">
            ● SYSTEM INITIALIZING
          </span>
        </header>

        <section className="welcome">
          <span>ULTIMATE SECURITY FRAMEWORK</span>
          <h2>Welcome to WiFi Auditor.</h2>
          <p>
            Your centralized workspace for
            authorized wireless security auditing.
          </p>
        </section>

        <section className="stats">
          {[
            ["Networks Discovered", "0"],
            ["Security Findings", "0"],
            ["Active Audits", "0"],
            ["Reports Generated", "0"],
          ].map(([label, value]) => (
            <article className="stat-card" key={label}>
              <h3>{value}</h3>
              <p>{label}</p>
            </article>
          ))}
        </section>

        <section className="activity-card">
          <h2>System Overview</h2>
          <p>
            Dashboard foundation initialized.
            Backend integration is pending.
          </p>
        </section>
      </section>
    </main>
  );
}

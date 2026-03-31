interface DashboardCardProps {
  title: string;
  value: string | number;
  icon: string;
  subtitle?: string;
}

export default function DashboardCard({
  title,
  value,
  icon,
  subtitle,
}: DashboardCardProps) {
  return (
    <div
      style={{
        background: "var(--bg-card)",
        border: "1px solid var(--border-color)",
        borderRadius: "var(--radius)",
        padding: "20px",
        transition: "box-shadow 0.2s ease",
      }}
      onMouseEnter={(e) => {
        e.currentTarget.style.boxShadow = "var(--shadow-md)";
      }}
      onMouseLeave={(e) => {
        e.currentTarget.style.boxShadow = "none";
      }}
    >
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start" }}>
        <div>
          <p
            style={{
              color: "var(--text-secondary)",
              fontSize: "13px",
              fontWeight: 500,
              marginBottom: "8px",
            }}
          >
            {title}
          </p>
          <p
            style={{
              fontSize: "24px",
              fontWeight: 600,
              color: "var(--text-primary)",
              lineHeight: 1.2,
            }}
          >
            {value}
          </p>
          {subtitle && (
            <p style={{ fontSize: "12px", color: "var(--text-muted)", marginTop: "6px" }}>
              {subtitle}
            </p>
          )}
        </div>
        <div
          style={{
            width: "36px",
            height: "36px",
            borderRadius: "var(--radius)",
            background: "var(--bg-secondary)",
            display: "flex",
            alignItems: "center",
            justifyContent: "center",
            fontSize: "18px",
          }}
        >
          {icon}
        </div>
      </div>
    </div>
  );
}

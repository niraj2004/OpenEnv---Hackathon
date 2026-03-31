"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import { apiFetch } from "@/lib/api";
import ChatInterface from "@/components/ChatInterface";

interface Stats {
  total_students: number;
  total_fee_collected: number;
  students_placed: number;
}

export default function AdminDashboard() {
  const router = useRouter();
  const [stats, setStats] = useState<Stats | null>(null);

  useEffect(() => {
    const user = JSON.parse(localStorage.getItem("user") || "{}");
    if (!user.id) {
      router.push("/");
      return;
    }
    apiFetch("/dashboard/stats")
      .then((res) => res.json())
      .then((data) => setStats(data.stats))
      .catch(console.error);
  }, [router]);

  const suggestedQueries = [
    "Total fee collection?",
    "Department with most backlogs?",
    "Students placed this year?",
    "Average CGPA across departments?",
    "Upcoming placement drives",
  ];

  return (
    <div style={{ display: "flex", height: "100vh", overflow: "hidden" }}>
      <aside
        style={{
          width: "260px",
          minWidth: "260px",
          borderRight: "1px solid var(--border-color)",
          background: "var(--bg-secondary)",
          display: "flex",
          flexDirection: "column",
        }}
      >
        <div style={{ padding: "16px 16px 12px", borderBottom: "1px solid var(--border-color)" }}>
          <div style={{ display: "flex", alignItems: "center", gap: "8px", marginBottom: "4px" }}>
            <span style={{ fontWeight: 600, fontSize: "15px", color: "var(--text-primary)" }}>
              GeoMind
            </span>
            <span
              style={{
                padding: "1px 6px",
                background: "var(--bg-primary)",
                borderRadius: "4px",
                fontSize: "10px",
                fontWeight: 500,
                color: "var(--text-muted)",
                border: "1px solid var(--border-color)",
              }}
            >
              Admin
            </span>
          </div>
          <p style={{ fontSize: "12px", color: "var(--text-muted)" }}>Administrator</p>
        </div>

        <div style={{ padding: "12px", flex: 1, overflowY: "auto" }}>
          <p
            style={{
              fontSize: "11px",
              fontWeight: 500,
              color: "var(--text-muted)",
              textTransform: "uppercase",
              letterSpacing: "0.5px",
              marginBottom: "8px",
              padding: "0 4px",
            }}
          >
            Institution Overview
          </p>

          <div style={{ display: "flex", flexDirection: "column", gap: "6px" }}>
            <SidebarStat label="Total Students" value={String(stats?.total_students ?? "—")} />
            <SidebarStat
              label="Fee Collected"
              value={stats ? `₹${stats.total_fee_collected.toLocaleString()}` : "—"}
            />
            <SidebarStat label="Students Placed" value={String(stats?.students_placed ?? 0)} />
          </div>
        </div>

        <div style={{ padding: "12px", borderTop: "1px solid var(--border-color)" }}>
          <button
            onClick={() => {
              localStorage.clear();
              router.push("/");
            }}
            style={{
              width: "100%",
              padding: "8px",
              background: "transparent",
              border: "1px solid var(--border-color)",
              borderRadius: "6px",
              color: "var(--text-secondary)",
              cursor: "pointer",
              fontSize: "13px",
            }}
          >
            Log out
          </button>
        </div>
      </aside>

      <main
        style={{
          flex: 1,
          display: "flex",
          flexDirection: "column",
          overflow: "hidden",
          background: "var(--bg-primary)",
        }}
      >
        <ChatInterface suggestedQueries={suggestedQueries} fullHeight />
      </main>
    </div>
  );
}

function SidebarStat({
  label,
  value,
  warning = false,
}: {
  label: string;
  value: string;
  warning?: boolean;
}) {
  return (
    <div
      style={{
        padding: "10px 12px",
        background: "var(--bg-primary)",
        border: "1px solid var(--border-color)",
        borderRadius: "6px",
      }}
    >
      <p style={{ fontSize: "11px", color: "var(--text-muted)", marginBottom: "2px" }}>{label}</p>
      <p
        style={{
          fontSize: "16px",
          fontWeight: 600,
          color: warning ? "#dc2626" : "var(--text-primary)",
        }}
      >
        {value}
      </p>
    </div>
  );
}

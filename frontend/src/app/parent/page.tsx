"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import { apiFetch } from "@/lib/api";
import ChatInterface from "@/components/ChatInterface";

interface Stats {
  child_name: string;
  child_cgpa: number;
  child_attendance: number;
  child_pending_fees: number;
}

export default function ParentDashboard() {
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
    "How is my child's attendance?",
    "What is my child's CGPA?",
    "Any pending fees?",
    "Upcoming exams?",
    "Library books due?",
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
              Parent
            </span>
          </div>
          <p style={{ fontSize: "12px", color: "var(--text-muted)" }}>
            {stats?.child_name ? `Parent of ${stats.child_name}` : "Parent"}
          </p>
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
            Child&apos;s Overview
          </p>

          <div style={{ display: "flex", flexDirection: "column", gap: "6px" }}>
            <SidebarStat label="CGPA" value={stats?.child_cgpa?.toFixed(1) || "—"} />
            <SidebarStat
              label="Attendance"
              value={stats ? `${stats.child_attendance}%` : "—"}
              warning={stats ? stats.child_attendance < 75 : false}
            />
            <SidebarStat
              label="Pending Fees"
              value={
                stats
                  ? stats.child_pending_fees > 0
                    ? `₹${stats.child_pending_fees.toLocaleString()}`
                    : "All Clear"
                  : "—"
              }
            />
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

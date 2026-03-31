"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import { apiFetch } from "@/lib/api";
import ChatInterface from "@/components/ChatInterface";

interface Stats {
  cgpa: number;
  avg_attendance: number;
  pending_fees: number;
  books_issued: number;
}

export default function StudentDashboard() {
  const router = useRouter();
  const [stats, setStats] = useState<Stats | null>(null);
  const [userName, setUserName] = useState("Student");

  useEffect(() => {
    const user = JSON.parse(localStorage.getItem("user") || "{}");
    if (!user.id || user.role === undefined) {
      router.push("/");
      return;
    }
    const name = user.email?.split("@")[0]?.replace(".", " ") || "Student";
    setUserName(name.charAt(0).toUpperCase() + name.slice(1));

    apiFetch("/dashboard/stats")
      .then((res) => res.json())
      .then((data) => setStats(data.stats))
      .catch(console.error);
  }, [router]);

  const suggestedQueries = [
    "What is my CGPA?",
    "My attendance in DBMS?",
    "Any library fines?",
    "Am I eligible for TCS?",
    "Pending fees?",
  ];

  return (
    <div style={{ display: "flex", height: "100vh", overflow: "hidden" }}>
      {/* Sidebar */}
      <aside
        style={{
          width: "260px",
          minWidth: "260px",
          borderRight: "1px solid var(--border-color)",
          background: "var(--bg-secondary)",
          display: "flex",
          flexDirection: "column",
          padding: "0",
          overflow: "hidden",
        }}
      >
        {/* Header */}
        <div
          style={{
            padding: "16px 16px 12px",
            borderBottom: "1px solid var(--border-color)",
          }}
        >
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
              Student
            </span>
          </div>
          <p style={{ fontSize: "12px", color: "var(--text-muted)" }}>
            {userName}
          </p>
        </div>

        {/* Stats */}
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
            Overview
          </p>

          <div style={{ display: "flex", flexDirection: "column", gap: "6px" }}>
            <SidebarStat label="CGPA" value={stats?.cgpa?.toFixed(1) || "—"} />
            <SidebarStat
              label="Avg Attendance"
              value={stats ? `${stats.avg_attendance}%` : "—"}
              warning={stats ? stats.avg_attendance < 75 : false}
            />
            <SidebarStat
              label="Pending Fees"
              value={
                stats
                  ? stats.pending_fees > 0
                    ? `₹${stats.pending_fees.toLocaleString()}`
                    : "All Clear"
                  : "—"
              }
            />
            <SidebarStat label="Books Issued" value={String(stats?.books_issued ?? "—")} />
          </div>
        </div>

        {/* Logout */}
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

      {/* Main Chat Area */}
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

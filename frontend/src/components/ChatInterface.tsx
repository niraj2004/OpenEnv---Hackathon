"use client";

import { useState, useRef, useEffect } from "react";
import { apiFetch } from "@/lib/api";

interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
  source?: string;
  timestamp: Date;
}

interface ChatInterfaceProps {
  suggestedQueries?: string[];
  fullHeight?: boolean;
}

export default function ChatInterface({
  suggestedQueries = [],
  fullHeight = false,
}: ChatInterfaceProps) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const sendMessage = async (query: string) => {
    if (!query.trim() || loading) return;

    const userMsg: Message = {
      id: Date.now().toString(),
      role: "user",
      content: query.trim(),
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMsg]);
    setInput("");
    setLoading(true);

    try {
      const res = await apiFetch("/chat", {
        method: "POST",
        body: JSON.stringify({
          query: query.trim(),
          history: messages.map((m) => ({
            role: m.role,
            content: m.content,
          })),
        }),
      });

      const data = await res.json();

      const answerText = data.answer || "Sorry, I couldn't process that query.";
      const cleanAnswer = answerText
        .split("\n")
        .filter((line: string) => !line.startsWith("SQL:") && !line.startsWith("SQL Response:"))
        .join("\n")
        .trim();

      const aiMsg: Message = {
        id: (Date.now() + 1).toString(),
        role: "assistant",
        content: cleanAnswer,
        source: data.source,
        timestamp: new Date(),
      };

      setMessages((prev) => [...prev, aiMsg]);
    } catch {
      const errorMsg: Message = {
        id: (Date.now() + 1).toString(),
        role: "assistant",
        content: "Sorry, something went wrong. Please try again.",
        timestamp: new Date(),
      };
      setMessages((prev) => [...prev, errorMsg]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        height: fullHeight ? "100%" : "500px",
        overflow: "hidden",
        ...(fullHeight
          ? {}
          : {
              background: "var(--bg-card)",
              border: "1px solid var(--border-color)",
              borderRadius: "var(--radius)",
            }),
      }}
    >
      {/* Messages */}
      <div
        style={{
          flex: 1,
          overflowY: "auto",
          padding: fullHeight ? "24px 0" : "20px",
          display: "flex",
          flexDirection: "column",
          gap: "16px",
        }}
      >
        {messages.length === 0 && (
          <div
            style={{
              flex: 1,
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              justifyContent: "center",
              color: "var(--text-muted)",
              padding: "40px",
            }}
          >
            <p
              style={{
                fontWeight: 500,
                fontSize: "16px",
                color: "var(--text-secondary)",
                marginBottom: "4px",
              }}
            >
              How can I help you today?
            </p>
            <p style={{ fontSize: "13px", color: "var(--text-muted)" }}>
              Ask about grades, attendance, fees, library, or placements
            </p>
          </div>
        )}

        <div style={{ maxWidth: "720px", margin: "0 auto", width: "100%", padding: "0 24px" }}>
          {messages.map((msg) => (
            <div
              key={msg.id}
              style={{
                marginBottom: "16px",
              }}
            >
              {/* Role label */}
              <p
                style={{
                  fontSize: "12px",
                  fontWeight: 600,
                  marginBottom: "4px",
                  color: msg.role === "user" ? "var(--text-primary)" : "var(--text-secondary)",
                }}
              >
                {msg.role === "user" ? "You" : "GeoMind"}
              </p>
              {/* Content */}
              <div
                style={{
                  fontSize: "14px",
                  lineHeight: "1.7",
                  color: "var(--text-primary)",
                  whiteSpace: "pre-wrap",
                }}
              >
                {msg.content}
              </div>
              {msg.source && msg.source !== "chat" && msg.source !== "error" && (
                <span
                  style={{
                    display: "inline-block",
                    marginTop: "6px",
                    fontSize: "11px",
                    color: "var(--text-muted)",
                    fontWeight: 500,
                  }}
                >
                  Source: {msg.source === "sql" ? "Database" : "Document"}
                </span>
              )}
              {/* Separator */}
              <div
                style={{
                  borderBottom: "1px solid var(--border-light)",
                  marginTop: "16px",
                }}
              />
            </div>
          ))}

          {loading && (
            <div style={{ marginBottom: "16px" }}>
              <p
                style={{
                  fontSize: "12px",
                  fontWeight: 600,
                  marginBottom: "6px",
                  color: "var(--text-secondary)",
                }}
              >
                GeoMind
              </p>
              <div
                style={{
                  fontSize: "14px",
                  color: "var(--text-muted)",
                }}
              >
                Thinking...
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* Bottom input area */}
      <div
        style={{
          borderTop: "1px solid var(--border-color)",
          padding: "16px 24px",
          background: "var(--bg-primary)",
        }}
      >
        {/* Suggested queries */}
        {suggestedQueries.length > 0 && messages.length === 0 && (
          <div
            style={{
              display: "flex",
              flexWrap: "wrap",
              gap: "6px",
              marginBottom: "12px",
              maxWidth: "720px",
              margin: "0 auto 12px",
            }}
          >
            {suggestedQueries.map((q, i) => (
              <button
                key={i}
                onClick={() => sendMessage(q)}
                style={{
                  padding: "6px 12px",
                  background: "var(--bg-primary)",
                  border: "1px solid var(--border-color)",
                  borderRadius: "6px",
                  color: "var(--text-secondary)",
                  fontSize: "12px",
                  cursor: "pointer",
                  transition: "all 0.15s",
                  whiteSpace: "nowrap",
                }}
                onMouseEnter={(e) => {
                  e.currentTarget.style.borderColor = "#9ca3af";
                  e.currentTarget.style.color = "var(--text-primary)";
                }}
                onMouseLeave={(e) => {
                  e.currentTarget.style.borderColor = "var(--border-color)";
                  e.currentTarget.style.color = "var(--text-secondary)";
                }}
              >
                {q}
              </button>
            ))}
          </div>
        )}

        {/* Input row */}
        <div
          style={{
            maxWidth: "720px",
            margin: "0 auto",
            display: "flex",
            gap: "8px",
          }}
        >
          <input
            id="chat-input"
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && sendMessage(input)}
            placeholder="Message GeoMind..."
            style={{
              flex: 1,
              padding: "10px 14px",
              background: "var(--bg-secondary)",
              border: "1px solid var(--border-color)",
              borderRadius: "var(--radius)",
              color: "var(--text-primary)",
              fontSize: "14px",
              outline: "none",
            }}
          />
          <button
            id="send-button"
            onClick={() => sendMessage(input)}
            disabled={loading || !input.trim()}
            style={{
              padding: "10px 16px",
              background: loading || !input.trim() ? "#e5e7eb" : "#111827",
              border: "none",
              borderRadius: "var(--radius)",
              color: loading || !input.trim() ? "#9ca3af" : "#ffffff",
              fontSize: "14px",
              fontWeight: 500,
              cursor: loading || !input.trim() ? "not-allowed" : "pointer",
            }}
          >
            Send
          </button>
        </div>
      </div>
    </div>
  );
}

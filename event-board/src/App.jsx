// App.jsx — Springfield Neighbor Association Event Board
// Root component managing app state, view routing, and localStorage persistence
// Views: "home" | "post" (no router needed — conditional rendering with useState)

import { useState, useEffect } from "react";
import Header from "./components/Header";
import EventCard from "./components/EventCard";
import PostEventForm from "./components/PostEventForm";
import RSVPModal from "./components/RSVPModal";
import { seedEvents } from "./data/seedEvents";
import { sortByDateAsc } from "./utils/formatDate";

const STORAGE_KEY = "sna-events-v1";
const PASSWORD = "springvale";
const AUTH_KEY = "sna-auth";

// Load events from localStorage, falling back to seed data on first visit
function loadEvents() {
  try {
    const stored = localStorage.getItem(STORAGE_KEY);
    if (stored) return JSON.parse(stored);
  } catch {
    // If localStorage is unavailable or corrupt, start fresh with seeds
  }
  return seedEvents;
}

function PasswordGate({ onUnlock }) {
  const [input, setInput] = useState("");
  const [error, setError] = useState(false);

  function handleSubmit(e) {
    e.preventDefault();
    if (input === PASSWORD) {
      sessionStorage.setItem(AUTH_KEY, "1");
      onUnlock();
    } else {
      setError(true);
      setInput("");
    }
  }

  return (
    <div
      className="min-h-screen flex items-center justify-center font-source-sans"
      style={{ backgroundColor: "#FDF6EC" }}
    >
      <div className="bg-white rounded-2xl shadow-md px-8 py-10 flex flex-col items-center gap-5 w-full max-w-sm mx-4">
        <span className="text-4xl">🏡</span>
        <h1 className="font-playfair text-2xl font-semibold" style={{ color: "#2D5016" }}>
          Springfield Neighbor Association
        </h1>
        <p className="text-sm text-center" style={{ color: "#666" }}>
          Enter the neighborhood password to access the event board.
        </p>
        <form onSubmit={handleSubmit} className="w-full flex flex-col gap-3">
          <input
            type="password"
            value={input}
            onChange={(e) => { setInput(e.target.value); setError(false); }}
            placeholder="Password"
            autoFocus
            className="w-full rounded-xl border px-4 py-3 text-sm outline-none focus:ring-2"
            style={{
              borderColor: error ? "#8B2500" : "#C8DDB0",
              ringColor: "#2D5016",
            }}
          />
          {error && (
            <p className="text-xs text-center" style={{ color: "#8B2500" }}>
              Incorrect password. Please try again.
            </p>
          )}
          <button
            type="submit"
            className="w-full rounded-xl py-3 text-sm font-semibold text-white transition-opacity hover:opacity-90"
            style={{ backgroundColor: "#2D5016" }}
          >
            Enter
          </button>
        </form>
      </div>
    </div>
  );
}

export default function App() {
  // "home" | "post" — which main view is visible
  const [view, setView] = useState("home");
  const [authed, setAuthed] = useState(() => sessionStorage.getItem(AUTH_KEY) === "1");

  // All events, persisted to localStorage
  const [events, setEvents] = useState(loadEvents);

  // The event that has the RSVP modal open (null = closed)
  const [rsvpEvent, setRsvpEvent] = useState(null);

  // Persist events to localStorage whenever they change
  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(events));
    } catch {
      // Silently fail if storage is full or blocked
    }
  }, [events]);

  // ── Event handlers ────────────────────────────────────────────────────────

  // Add a newly posted event to the list and return home
  function handlePostEvent(newEvent) {
    setEvents((prev) => [...prev, newEvent]);
    setView("home");
  }

  // Remove an event from the list by id
  function handleDeleteEvent(eventId) {
    setEvents((prev) => prev.filter((evt) => evt.id !== eventId));
  }

  // Open the RSVP modal for a specific event
  function handleRsvpClick(event) {
    setRsvpEvent(event);
  }

  // Add an RSVP to the matching event and close the modal
  function handleRsvpSubmit(rsvpData) {
    setEvents((prev) =>
      prev.map((evt) =>
        evt.id === rsvpEvent.id
          ? { ...evt, rsvps: [...evt.rsvps, rsvpData] }
          : evt
      )
    );
    setRsvpEvent(null);
  }

  // ── Derived data ──────────────────────────────────────────────────────────

  // Events sorted soonest-first for display on the board
  const sortedEvents = sortByDateAsc(events);

  // ── Render ────────────────────────────────────────────────────────────────

  if (!authed) {
    return <PasswordGate onUnlock={() => setAuthed(true)} />;
  }

  // "Post a Gathering" form view — full-page, no header
  if (view === "post") {
    return (
      <PostEventForm
        onSubmit={handlePostEvent}
        onCancel={() => setView("home")}
      />
    );
  }

  // Home view — the neighborhood board
  return (
    <div
      className="min-h-screen font-source-sans"
      style={{ backgroundColor: "#FDF6EC" }}
    >
      {/* Sticky header with app title and Post button */}
      <Header onPostClick={() => setView("post")} />

      {/* Main board content */}
      <main className="px-4 py-5 max-w-lg mx-auto flex flex-col gap-4">

        {/* Section label — feels like a cork board header card */}
        <div className="flex items-center gap-2">
          <span className="text-base font-semibold" style={{ color: "#2D5016" }}>
            📌 Upcoming Gatherings
          </span>
          <span
            className="text-xs font-semibold rounded-full px-2 py-0.5"
            style={{ backgroundColor: "#E8F0D8", color: "#2D5016" }}
          >
            {sortedEvents.length}
          </span>
        </div>

        {/* Empty state — encouraging, friendly tone */}
        {sortedEvents.length === 0 ? (
          <div
            className="rounded-2xl border-2 border-dashed px-6 py-10 text-center flex flex-col items-center gap-3"
            style={{ borderColor: "#C8DDB0" }}
          >
            <span className="text-4xl">🏡</span>
            <p className="font-playfair text-lg font-semibold" style={{ color: "#2D5016" }}>
              The board is quiet...
            </p>
            <p className="text-sm" style={{ color: "#666" }}>
              Be the first to bring the neighborhood together! Post a cookout,
              a workday, a walk — anything goes.
            </p>
            <button
              onClick={() => setView("post")}
              className="mt-2 rounded-xl px-5 py-2.5 text-sm font-semibold text-white transition-opacity hover:opacity-90"
              style={{ backgroundColor: "#8B2500" }}
            >
              Post the First Gathering
            </button>
          </div>
        ) : (
          // Event cards list
          sortedEvents.map((event) => (
            <EventCard
              key={event.id}
              event={event}
              onRsvpClick={handleRsvpClick}
              onDeleteClick={handleDeleteEvent}
            />
          ))
        )}

        {/* Footer credit */}
        <p
          className="text-center text-xs pt-4 pb-6"
          style={{ color: "#AAA" }}
        >
          Springfield Neighbor Association · Springfield, VA
        </p>
      </main>

      {/* RSVP Modal — rendered as overlay when an event is selected */}
      {rsvpEvent && (
        <RSVPModal
          event={rsvpEvent}
          onSubmit={handleRsvpSubmit}
          onClose={() => setRsvpEvent(null)}
        />
      )}
    </div>
  );
}

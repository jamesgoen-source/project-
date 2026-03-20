// EventCard — displays a single community event on the board
// Shows event details, attendee count, and an RSVP button

import { formatDateTime } from "../utils/formatDate";

export default function EventCard({ event, onRsvpClick, onDeleteClick }) {
  const { title, date, time, location, hostFirst, hostLast, description, rsvps } = event;

  // Build a comma-separated list of attendee first names (up to 5, then "...")
  const attendeeNames = rsvps.map((r) => r.firstName);
  const displayNames =
    attendeeNames.length > 5
      ? attendeeNames.slice(0, 5).join(", ") + "..."
      : attendeeNames.join(", ");

  return (
    <article
      className="bg-white rounded-2xl shadow-md px-5 py-5 flex flex-col gap-3"
      style={{ boxShadow: "0 2px 12px rgba(0,0,0,0.08)" }}
    >
      {/* Event title — prominent Playfair Display serif */}
      <h2
        className="font-playfair text-2xl font-semibold leading-tight"
        style={{ color: "#2D5016" }}
      >
        {title}
      </h2>

      {/* Date, time, and location meta */}
      <div className="flex flex-col gap-1 text-sm font-source-sans" style={{ color: "#555" }}>
        <span className="flex items-center gap-1">
          <span>📅</span>
          <span>{formatDateTime(date, time)}</span>
        </span>
        <span className="flex items-center gap-1">
          <span>📍</span>
          <span>{location}</span>
        </span>
        <span className="flex items-center gap-1">
          <span>👤</span>
          <span>
            Hosted by <strong>{hostFirst} {hostLast}.</strong>
          </span>
        </span>
      </div>

      {/* Optional description */}
      {description && (
        <p className="text-sm font-source-sans leading-relaxed" style={{ color: "#444" }}>
          {description}
        </p>
      )}

      {/* Divider */}
      <hr style={{ borderColor: "#EDE8DF" }} />

      {/* RSVP count + attendee names */}
      <div className="flex flex-col gap-1">
        <p className="text-sm font-semibold font-source-sans" style={{ color: "#2D5016" }}>
          👋 {rsvps.length} neighbor{rsvps.length !== 1 ? "s" : ""} going
        </p>
        {attendeeNames.length > 0 && (
          <p className="text-xs font-source-sans" style={{ color: "#777" }}>
            {displayNames}
          </p>
        )}
      </div>

      {/* Actions row: RSVP + Delete */}
      <div className="mt-1 flex gap-2">
        <button
          onClick={() => onRsvpClick(event)}
          className="flex-1 rounded-xl py-3 text-sm font-semibold font-source-sans text-white transition-opacity hover:opacity-90 active:opacity-80"
          style={{ backgroundColor: "#2D5016" }}
          aria-label={`RSVP to ${title}`}
        >
          RSVP
        </button>
        <button
          onClick={() => onDeleteClick(event.id)}
          className="rounded-xl px-4 py-3 text-sm font-semibold font-source-sans text-white transition-opacity hover:opacity-90 active:opacity-80"
          style={{ backgroundColor: "#8B2500" }}
          aria-label={`Delete ${title}`}
        >
          Delete
        </button>
      </div>
    </article>
  );
}

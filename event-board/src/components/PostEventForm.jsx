// PostEventForm — full-page form for neighbors to post a new event
// All fields required except Description; on submit passes event up to App state

import { useState } from "react";

const MAX_DESC_LENGTH = 300;

// Generates a simple unique ID for new events
function generateId() {
  return `evt-${Date.now()}-${Math.random().toString(36).slice(2, 7)}`;
}

export default function PostEventForm({ onSubmit, onCancel }) {
  const [form, setForm] = useState({
    title: "",
    date: "",
    time: "",
    location: "",
    hostFirst: "",
    hostLast: "",
    description: "",
  });

  // Track per-field validation errors
  const [errors, setErrors] = useState({});

  // Generic field change handler
  function handleChange(e) {
    const { name, value } = e.target;
    // Enforce single-character last initial
    if (name === "hostLast" && value.length > 1) return;
    setForm((prev) => ({ ...prev, [name]: value }));
    // Clear error on change
    if (errors[name]) setErrors((prev) => ({ ...prev, [name]: "" }));
  }

  // Validate and submit
  function handleSubmit(e) {
    e.preventDefault();

    const newErrors = {};
    if (!form.title.trim()) newErrors.title = "Please give your event a title.";
    if (!form.date) newErrors.date = "Please pick a date.";
    if (!form.time) newErrors.time = "Please pick a time.";
    if (!form.location.trim()) newErrors.location = "Please add a location.";
    if (!form.hostFirst.trim()) newErrors.hostFirst = "Please enter your first name.";
    if (!form.hostLast.trim()) newErrors.hostLast = "Please enter your last initial.";

    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors);
      return;
    }

    // Build the new event object
    const newEvent = {
      id: generateId(),
      title: form.title.trim(),
      date: form.date,
      time: form.time,
      location: form.location.trim(),
      hostFirst: form.hostFirst.trim(),
      hostLast: form.hostLast.trim().toUpperCase(),
      description: form.description.trim(),
      rsvps: [],
    };

    onSubmit(newEvent);
  }

  const descCharsLeft = MAX_DESC_LENGTH - form.description.length;

  return (
    <div className="min-h-screen font-source-sans" style={{ backgroundColor: "#FDF6EC" }}>
      {/* Form header */}
      <div className="px-4 py-5" style={{ backgroundColor: "#2D5016" }}>
        <h1 className="font-playfair text-2xl font-bold text-white">Post a Gathering</h1>
        <p className="text-sm mt-1" style={{ color: "#C8DDB0" }}>
          Share something fun with the neighborhood
        </p>
      </div>

      <form onSubmit={handleSubmit} noValidate className="px-4 py-6 flex flex-col gap-5 max-w-lg mx-auto">

        {/* Event Title */}
        <div className="flex flex-col gap-1.5">
          <label className="text-sm font-semibold" style={{ color: "#2D5016" }} htmlFor="title">
            Event Title <span style={{ color: "#8B2500" }}>*</span>
          </label>
          <input
            id="title"
            name="title"
            type="text"
            value={form.title}
            onChange={handleChange}
            placeholder="e.g. Block Party on Maple Drive"
            className="rounded-xl border px-4 py-3 text-sm outline-none focus:ring-2"
            style={{
              borderColor: errors.title ? "#8B2500" : "#D6CFC4",
              focusRingColor: "#2D5016",
              backgroundColor: "#fff",
            }}
          />
          {errors.title && <p className="text-xs" style={{ color: "#8B2500" }}>{errors.title}</p>}
        </div>

        {/* Date + Time row */}
        <div className="flex gap-3">
          <div className="flex flex-col gap-1.5 flex-1">
            <label className="text-sm font-semibold" style={{ color: "#2D5016" }} htmlFor="date">
              Date <span style={{ color: "#8B2500" }}>*</span>
            </label>
            <input
              id="date"
              name="date"
              type="date"
              value={form.date}
              onChange={handleChange}
              className="rounded-xl border px-4 py-3 text-sm outline-none focus:ring-2 w-full"
              style={{ borderColor: errors.date ? "#8B2500" : "#D6CFC4", backgroundColor: "#fff" }}
            />
            {errors.date && <p className="text-xs" style={{ color: "#8B2500" }}>{errors.date}</p>}
          </div>

          <div className="flex flex-col gap-1.5 flex-1">
            <label className="text-sm font-semibold" style={{ color: "#2D5016" }} htmlFor="time">
              Time <span style={{ color: "#8B2500" }}>*</span>
            </label>
            <input
              id="time"
              name="time"
              type="time"
              value={form.time}
              onChange={handleChange}
              className="rounded-xl border px-4 py-3 text-sm outline-none focus:ring-2 w-full"
              style={{ borderColor: errors.time ? "#8B2500" : "#D6CFC4", backgroundColor: "#fff" }}
            />
            {errors.time && <p className="text-xs" style={{ color: "#8B2500" }}>{errors.time}</p>}
          </div>
        </div>

        {/* Location */}
        <div className="flex flex-col gap-1.5">
          <label className="text-sm font-semibold" style={{ color: "#2D5016" }} htmlFor="location">
            Location <span style={{ color: "#8B2500" }}>*</span>
          </label>
          <input
            id="location"
            name="location"
            type="text"
            value={form.location}
            onChange={handleChange}
            placeholder="e.g. 123 Oak Street or Huntsman Lake Park"
            className="rounded-xl border px-4 py-3 text-sm outline-none focus:ring-2"
            style={{ borderColor: errors.location ? "#8B2500" : "#D6CFC4", backgroundColor: "#fff" }}
          />
          {errors.location && <p className="text-xs" style={{ color: "#8B2500" }}>{errors.location}</p>}
        </div>

        {/* Host Name — First + Last Initial */}
        <div className="flex flex-col gap-1.5">
          <label className="text-sm font-semibold" style={{ color: "#2D5016" }}>
            Your Name <span style={{ color: "#8B2500" }}>*</span>
          </label>
          <div className="flex gap-3">
            <div className="flex flex-col gap-1 flex-1">
              <input
                id="hostFirst"
                name="hostFirst"
                type="text"
                value={form.hostFirst}
                onChange={handleChange}
                placeholder="First name"
                className="rounded-xl border px-4 py-3 text-sm outline-none focus:ring-2"
                style={{ borderColor: errors.hostFirst ? "#8B2500" : "#D6CFC4", backgroundColor: "#fff" }}
              />
              {errors.hostFirst && <p className="text-xs" style={{ color: "#8B2500" }}>{errors.hostFirst}</p>}
            </div>
            <div className="flex flex-col gap-1" style={{ width: "80px" }}>
              <input
                id="hostLast"
                name="hostLast"
                type="text"
                value={form.hostLast}
                onChange={handleChange}
                placeholder="Initial"
                maxLength={1}
                className="rounded-xl border px-4 py-3 text-sm outline-none focus:ring-2 text-center"
                style={{ borderColor: errors.hostLast ? "#8B2500" : "#D6CFC4", backgroundColor: "#fff" }}
              />
              {errors.hostLast && <p className="text-xs" style={{ color: "#8B2500" }}>{errors.hostLast}</p>}
            </div>
          </div>
          <p className="text-xs" style={{ color: "#888" }}>
            Displays as "{form.hostFirst || "Margaret"} {form.hostLast ? form.hostLast.toUpperCase() + "." : "T."}"
          </p>
        </div>

        {/* Description — optional, with live character counter */}
        <div className="flex flex-col gap-1.5">
          <div className="flex items-center justify-between">
            <label className="text-sm font-semibold" style={{ color: "#2D5016" }} htmlFor="description">
              Description <span className="font-normal text-xs" style={{ color: "#888" }}>(optional)</span>
            </label>
            <span
              className="text-xs"
              style={{ color: descCharsLeft < 30 ? "#8B2500" : "#888" }}
            >
              {descCharsLeft} left
            </span>
          </div>
          <textarea
            id="description"
            name="description"
            value={form.description}
            onChange={handleChange}
            maxLength={MAX_DESC_LENGTH}
            rows={4}
            placeholder="Tell the neighborhood what to expect. What's on the menu? What should people bring?"
            className="rounded-xl border px-4 py-3 text-sm outline-none focus:ring-2 resize-none"
            style={{ borderColor: "#D6CFC4", backgroundColor: "#fff" }}
          />
        </div>

        {/* Action buttons */}
        <div className="flex flex-col gap-3 pt-1">
          <button
            type="submit"
            className="w-full rounded-xl py-3.5 text-sm font-semibold text-white transition-opacity hover:opacity-90 active:opacity-80"
            style={{ backgroundColor: "#8B2500" }}
          >
            Post Event
          </button>
          <button
            type="button"
            onClick={onCancel}
            className="w-full text-sm font-semibold py-2 transition-opacity hover:opacity-70"
            style={{ color: "#2D5016" }}
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
}

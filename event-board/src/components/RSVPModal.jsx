// RSVPModal — centered overlay for neighbors to RSVP to an event
// Collects first name, street/block, and an optional note
// Prevents duplicate RSVPs from same first name + street combo

import { useState, useEffect } from "react";

export default function RSVPModal({ event, onSubmit, onClose }) {
  const [form, setForm] = useState({ firstName: "", street: "", note: "" });
  const [errors, setErrors] = useState({});
  const [duplicateMsg, setDuplicateMsg] = useState("");

  // Lock background scroll while modal is open
  useEffect(() => {
    document.body.style.overflow = "hidden";
    return () => { document.body.style.overflow = ""; };
  }, []);

  // Close on Escape key
  useEffect(() => {
    function handleKey(e) {
      if (e.key === "Escape") onClose();
    }
    document.addEventListener("keydown", handleKey);
    return () => document.removeEventListener("keydown", handleKey);
  }, [onClose]);

  function handleChange(e) {
    const { name, value } = e.target;
    setForm((prev) => ({ ...prev, [name]: value }));
    if (errors[name]) setErrors((prev) => ({ ...prev, [name]: "" }));
    if (duplicateMsg) setDuplicateMsg("");
  }

  function handleSubmit(e) {
    e.preventDefault();

    const newErrors = {};
    if (!form.firstName.trim()) newErrors.firstName = "Please enter your first name.";
    if (!form.street.trim()) newErrors.street = "Please enter your street or block.";

    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors);
      return;
    }

    // Check for duplicate RSVP: same first name + same street on this event
    const alreadyRsvped = event.rsvps.some(
      (r) =>
        r.firstName.trim().toLowerCase() === form.firstName.trim().toLowerCase() &&
        r.street.trim().toLowerCase() === form.street.trim().toLowerCase()
    );

    if (alreadyRsvped) {
      setDuplicateMsg(
        `It looks like ${form.firstName} from ${form.street} is already on the list! 🎉`
      );
      return;
    }

    // Build RSVP object and pass up
    onSubmit({
      firstName: form.firstName.trim(),
      street: form.street.trim(),
      note: form.note.trim(),
    });
  }

  return (
    // Backdrop — clicking outside closes the modal
    <div
      className="fixed inset-0 z-50 flex items-center justify-center px-4"
      style={{ backgroundColor: "rgba(0,0,0,0.45)" }}
      onClick={(e) => { if (e.target === e.currentTarget) onClose(); }}
      role="dialog"
      aria-modal="true"
      aria-labelledby="rsvp-modal-title"
    >
      {/* Modal panel */}
      <div
        className="bg-white rounded-2xl w-full max-w-md max-h-[90vh] overflow-y-auto"
        style={{ boxShadow: "0 8px 32px rgba(0,0,0,0.18)" }}
      >
        {/* Modal header */}
        <div className="px-5 pt-5 pb-4 border-b" style={{ borderColor: "#EDE8DF" }}>
          <div className="flex items-start justify-between gap-3">
            <div>
              <p className="text-xs font-semibold uppercase tracking-wide mb-1" style={{ color: "#8B2500" }}>
                RSVP
              </p>
              <h2
                id="rsvp-modal-title"
                className="font-playfair text-xl font-semibold leading-snug"
                style={{ color: "#2D5016" }}
              >
                {event.title}
              </h2>
            </div>
            {/* Close button */}
            <button
              onClick={onClose}
              className="text-gray-400 hover:text-gray-600 text-2xl leading-none mt-0.5 shrink-0"
              aria-label="Close RSVP modal"
            >
              ×
            </button>
          </div>
        </div>

        {/* Form body */}
        <form onSubmit={handleSubmit} noValidate className="px-5 py-5 flex flex-col gap-4 font-source-sans">

          {/* Duplicate RSVP friendly message */}
          {duplicateMsg && (
            <div
              className="rounded-xl px-4 py-3 text-sm"
              style={{ backgroundColor: "#FFF3EC", color: "#8B2500", border: "1px solid #F5C5A3" }}
            >
              {duplicateMsg}
            </div>
          )}

          {/* First Name */}
          <div className="flex flex-col gap-1.5">
            <label className="text-sm font-semibold" style={{ color: "#2D5016" }} htmlFor="firstName">
              First Name <span style={{ color: "#8B2500" }}>*</span>
            </label>
            <input
              id="firstName"
              name="firstName"
              type="text"
              value={form.firstName}
              onChange={handleChange}
              placeholder="e.g. Margaret"
              autoComplete="given-name"
              className="rounded-xl border px-4 py-3 text-sm outline-none focus:ring-2"
              style={{ borderColor: errors.firstName ? "#8B2500" : "#D6CFC4", backgroundColor: "#fff" }}
            />
            {errors.firstName && <p className="text-xs" style={{ color: "#8B2500" }}>{errors.firstName}</p>}
          </div>

          {/* Street & Block */}
          <div className="flex flex-col gap-1.5">
            <label className="text-sm font-semibold" style={{ color: "#2D5016" }} htmlFor="street">
              Street & Block <span style={{ color: "#8B2500" }}>*</span>
            </label>
            <input
              id="street"
              name="street"
              type="text"
              value={form.street}
              onChange={handleChange}
              placeholder="e.g. 700 block of Maple Dr"
              className="rounded-xl border px-4 py-3 text-sm outline-none focus:ring-2"
              style={{ borderColor: errors.street ? "#8B2500" : "#D6CFC4", backgroundColor: "#fff" }}
            />
            {errors.street && <p className="text-xs" style={{ color: "#8B2500" }}>{errors.street}</p>}
            <p className="text-xs" style={{ color: "#888" }}>
              Your full address stays private — just the block helps neighbors know who's coming.
            </p>
          </div>

          {/* Note — optional */}
          <div className="flex flex-col gap-1.5">
            <label className="text-sm font-semibold" style={{ color: "#2D5016" }} htmlFor="note">
              Note <span className="font-normal text-xs" style={{ color: "#888" }}>(optional)</span>
            </label>
            <textarea
              id="note"
              name="note"
              value={form.note}
              onChange={handleChange}
              rows={3}
              placeholder="What are you bringing? Want to help set up?"
              className="rounded-xl border px-4 py-3 text-sm outline-none focus:ring-2 resize-none"
              style={{ borderColor: "#D6CFC4", backgroundColor: "#fff" }}
            />
          </div>

          {/* Action buttons */}
          <div className="flex flex-col gap-2 pt-1">
            <button
              type="submit"
              className="w-full rounded-xl py-3.5 text-sm font-semibold text-white transition-opacity hover:opacity-90 active:opacity-80"
              style={{ backgroundColor: "#2D5016" }}
            >
              Count Me In!
            </button>
            <button
              type="button"
              onClick={onClose}
              className="w-full text-sm font-semibold py-2 transition-opacity hover:opacity-70"
              style={{ color: "#555" }}
            >
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

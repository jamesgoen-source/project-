// Utility — format a date string (YYYY-MM-DD) into a friendly display format
// e.g. "2026-07-19" → "Saturday, July 19"
export function formatDate(dateStr) {
  // Parse as local date (avoid UTC offset shifting the day)
  const [year, month, day] = dateStr.split("-").map(Number);
  const date = new Date(year, month - 1, day);
  return date.toLocaleDateString("en-US", {
    weekday: "long",
    month: "long",
    day: "numeric",
  });
}

// Format a 24-hour time string into 12-hour display
// e.g. "15:00" → "3:00 PM"
export function formatTime(timeStr) {
  const [hourStr, minuteStr] = timeStr.split(":");
  const hour = parseInt(hourStr, 10);
  const minute = minuteStr;
  const ampm = hour >= 12 ? "PM" : "AM";
  const displayHour = hour % 12 === 0 ? 12 : hour % 12;
  return `${displayHour}:${minute} ${ampm}`;
}

// Combine date + time into one readable line
// e.g. "Saturday, July 19 · 3:00 PM"
export function formatDateTime(dateStr, timeStr) {
  return `${formatDate(dateStr)} · ${formatTime(timeStr)}`;
}

// Sort events by date ascending (soonest first)
export function sortByDateAsc(events) {
  return [...events].sort((a, b) => {
    const dateA = new Date(`${a.date}T${a.time}`);
    const dateB = new Date(`${b.date}T${b.time}`);
    return dateA - dateB;
  });
}

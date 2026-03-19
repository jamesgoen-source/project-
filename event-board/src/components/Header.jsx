// Header — top bar of the community board
// Shows the association name, tagline, and "Post a Gathering" button

export default function Header({ onPostClick }) {
  return (
    <header
      className="w-full px-4 py-5 flex flex-col gap-1"
      style={{ backgroundColor: "#2D5016" }}
    >
      {/* Association name */}
      <h1
        className="font-playfair text-2xl font-bold leading-tight text-white"
      >
        Springfield Neighbor Association
      </h1>

      {/* Tagline / board subtitle */}
      <p
        className="font-source-sans text-sm font-normal"
        style={{ color: "#C8DDB0" }}
      >
        Community Event Board
      </p>

      {/* "Post a Gathering" CTA — brick red to stand out from the green header */}
      <button
        onClick={onPostClick}
        className="mt-3 self-start rounded-xl px-5 py-2.5 text-sm font-semibold font-source-sans text-white transition-opacity hover:opacity-90 active:opacity-80"
        style={{ backgroundColor: "#8B2500" }}
        aria-label="Post a new gathering"
      >
        + Post a Gathering
      </button>
    </header>
  );
}

// Seed data — realistic Springfield, VA neighborhood events
// These preload the board so it doesn't look empty on first launch

export const seedEvents = [
  {
    id: "seed-1",
    title: "Summer Cookout at Lake Accotink Park",
    date: "2026-07-19",
    time: "15:00",
    location: "Lake Accotink Park — Pavilion 2",
    hostFirst: "Margaret",
    hostLast: "T",
    description:
      "Bring the family for a good old-fashioned cookout! The association is supplying burgers, dogs, and lemonade. Feel free to bring a side dish or dessert to share. Kids' games and lawn chairs welcome.",
    rsvps: [
      { firstName: "Tom", street: "700 block of Rolling Rd", note: "Bringing potato salad!" },
      { firstName: "Linda", street: "800 block of Maple Dr", note: "" },
      { firstName: "Carlos", street: "6200 block of Oak Ave", note: "Can help with setup" },
      { firstName: "Diane", street: "500 block of Cedar Ln", note: "" },
    ],
  },
  {
    id: "seed-2",
    title: "Community Garden Workday",
    date: "2026-06-28",
    time: "08:30",
    location: "Springfield Community Garden — 7600 Rolling Rd",
    hostFirst: "Robert",
    hostLast: "M",
    description:
      "Time to get our hands dirty! We'll be planting summer vegetables, weeding the herb beds, and fixing the fence along the north side. Gloves and tools provided — just bring yourself and a water bottle.",
    rsvps: [
      { firstName: "Priya", street: "6400 block of Gambrill Rd", note: "Bringing extra gloves" },
      { firstName: "James", street: "700 block of Heming Ave", note: "" },
    ],
  },
  {
    id: "seed-3",
    title: "Block Association Monthly Meeting",
    date: "2026-06-10",
    time: "19:00",
    location: "Springfield Community Center — Room B",
    hostFirst: "Susan",
    hostLast: "K",
    description:
      "Monthly check-in for the Springfield Neighbor Association. Agenda: traffic calming update on Commerce St, Fourth of July planning, and open forum. Light refreshments provided. All neighbors welcome!",
    rsvps: [
      { firstName: "Bill", street: "6100 block of Franconia Rd", note: "" },
      { firstName: "Angela", street: "800 block of Rolling Rd", note: "" },
      { firstName: "David", street: "6300 block of Oak Ave", note: "Will bring the sign-in sheet" },
    ],
  },
];

/* ==========================================================
   GAMEDEV DRINKUP TLV — edit this file to update the site,
   or use the editor at https://www.gamedevdrinkuptlv.com/edit/
   For a new event: update nextEvent below and replace images/cover.jpg
   with the new event cover (2:1 ratio, e.g. 1200x600).
   ========================================================== */
window.DRINKUP = {
  nextEvent: {
    // Start time in Israel time. Keep "+02:00" (winter) or "+03:00" (summer) at the end.
    // Set to null if the date isn't announced yet: the page will say "Date coming soon".
    start: "2027-01-07T19:00:00+02:00",
    end:   "2027-01-08T01:00:00+02:00",   // optional, used for "happening now"
    venue: "The Spot Tel Aviv",
    venueHe: "",
    address: "HaTa'arucha Street 3, 6350903 Tel Aviv, Israel",
    addressHe: "",
    mapUrl: "https://www.google.com/maps/search/?api=1&query=The%20Spot%20Tel%20Aviv%2C%20HaTa'arucha%20Street%203%2C%206350903%20Tel%20Aviv%2C%20Israel",
    // RSVP links for this event. Leave "" to show a greyed-out button.
    rsvp: {
      facebook: "https://www.facebook.com/events/2025869238109402",
      luma: "https://luma.com/nyuc8zue",
      meetup: "https://meetu.ps/e/QsgH7/t4VVP/i"
    }
  },

  // Photo shown in the hero after the event ends (instead of the old cover). Set to null to keep the cover.
  pastPhoto: "images/photo-1.jpg",

  // Community links. Leave "" to show the row as "soon"; delete a line to hide that row.
  // Possible keys: whatsapp, discord, facebook, luma (calendar), meetup (group).
  community: {
    whatsapp: "https://chat.whatsapp.com/GiWvNFXKStBCphLrCNKDMa",
    discord: "https://discord.gg/YdjrYY2PjG",
    facebook: "https://www.facebook.com/groups/2059814290888269",
    luma: "https://luma.com/calendar/cal-LYt50xnRfdI4tfb"
  }
};

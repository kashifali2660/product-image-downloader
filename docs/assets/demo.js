// The contact sheet on the home page: click a photo to skip it, then "download" the rest.
// Nothing is really downloaded; the drawings below are original.
(() => {
  const G = "#2f6b57", D = "#1f4a3c", R = "#17263a", W = "#f6f4ee";
  const mug = (x = 0, y = 0, s = 1, c = G, d = D) =>
    `<g transform="translate(${x} ${y}) scale(${s})"><path d="M66 40h11a11 11 0 0 1 11 11v8a11 11 0 0 1-11 11H66" fill="none" stroke="${d}" stroke-width="6"/>` +
    `<path d="M22 28h46v46a7 7 0 0 1-7 7H29a7 7 0 0 1-7-7z" fill="${c}"/><path d="M22 28h9v53h-2a7 7 0 0 1-7-7z" fill="${d}" opacity=".45"/>` +
    `<rect x="20" y="25" width="50" height="5" rx="2.5" fill="${R}"/></g>`;
  const bg = (c) => `<rect width="100" height="100" fill="${c}"/>`;
  const photos = [
    ["front", bg("#fff") + mug(-4, -2)],
    ["from above", bg("#fff") + `<path d="M73 45h16v10H73" fill="none" stroke="${D}" stroke-width="6"/><circle cx="48" cy="50" r="29" fill="${G}" stroke="${R}" stroke-width="4"/><circle cx="48" cy="50" r="22" fill="${W}"/>`],
    ["handle close-up", bg("#dfe7e2") + mug(-88, -62, 2.2)],
    ["on a table", bg("#cfdce6") + `<rect y="70" width="100" height="30" fill="#b98d5d"/>` + mug(14, 14, .72) + `<path d="M40 27q-5-6 0-12M52 27q-5-6 0-12" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>`],
    ["size", bg("#fff") + mug(8, 0, .8) + `<path d="M14 21v43M10 21h8M10 64h8M26 76h36M26 72v8M62 72v8" stroke="${R}" stroke-width="2"/><text x="44" y="92" font-size="10" font-weight="700" text-anchor="middle" fill="${R}">8 cm</text>`],
    ["three colours", bg("#fff") + mug(-4, 6, .56, "#b5432f", "#7f2c1e") + mug(24, 22, .56, "#d9a62e", "#9c741a") + mug(52, 38, .56)],
    ["in the sink", bg("#e8edf1") + `<path d="M12 56h76v26a8 8 0 0 1-8 8H20a8 8 0 0 1-8-8z" fill="#a9b7c4"/><path d="M58 10v18" stroke="#7b8b9b" stroke-width="7"/><path d="M58 30v16" stroke="#6fb1dd" stroke-width="4"/>` + mug(20, 30, .56)],
    ["gift box", bg("#f1e7d8") + `<path d="M20 38h60v46H20z" fill="#c69c6d"/><path d="M16 28h68v12H16z" fill="#a97f52"/><path d="M45 28h10v56H45z" fill="${G}"/><path d="M50 28q-18-16-20-5 0 6 20 5 18-16 20-5 0 6-20 5" fill="none" stroke="${G}" stroke-width="4"/>`],
  ];
  const sheet = document.getElementById("sheet"), save = document.getElementById("save"), note = document.getElementById("note");
  const chosen = new Set(photos.keys());
  const count = () => `${chosen.size} image${chosen.size === 1 ? "" : "s"}`;
  photos.forEach(([name, art], i) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "frame";
    b.setAttribute("aria-pressed", "true");
    b.setAttribute("aria-label", `Photo ${i + 1}, ${name}`);
    b.innerHTML = `<svg viewBox="0 0 100 100" aria-hidden="true">${art}</svg><span>${i + 1}</span>`;
    b.onclick = () => {
      chosen.has(i) ? chosen.delete(i) : chosen.add(i);
      b.setAttribute("aria-pressed", String(chosen.has(i)));
      save.textContent = `Download ZIP (${count()})`;
      save.disabled = !chosen.size;
      note.textContent = chosen.size === photos.length ? "Try it: click a photo to skip it." : `${photos.length - chosen.size} skipped.`;
    };
    sheet.append(b);
  });
  save.onclick = () => {
    note.textContent = `In the real extension, you'd now have "Enamel mug, green.zip" with ${count()}: 01.jpg${chosen.size > 1 ? ` to 0${chosen.size}.jpg` : ""}.`;
  };
})();

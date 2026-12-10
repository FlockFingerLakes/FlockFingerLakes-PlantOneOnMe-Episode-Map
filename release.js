// Both entry points select one published dataset on each page load.
window.loadEpisodeRelease = async function () {
  async function json(url, options) {
    const response = await fetch(url, options);
    if (!response.ok) throw new Error("Episode release unavailable. Please reload.");
    return response.json();
  }

  const { revision } = await json("release.json", { cache: "no-store" });
  if (!/^[a-f0-9]{40}$/.test(revision)) throw new Error("Invalid episode release.");
  const folder = `releases/${revision}/`;
  const result = await Promise.all([
    json(folder + "data.json"),
    json(folder + "category-icons.json")
  ]);
  document.querySelector("#release").textContent = "Release " + revision.slice(0, 12);
  return result;
};

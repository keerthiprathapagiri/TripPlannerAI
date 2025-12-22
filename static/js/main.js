const form = document.getElementById("planner-form");
const result = document.getElementById("result");
const loading = document.getElementById("loading");
const resultSection = document.getElementById("result-section");

if (form) {
  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    loading.classList.remove("hidden");
    result.innerHTML = "";

    const res = await fetch("/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        city: city.value,
        days: days.value,
        style: style.value
      })
    });

    const data = await res.json();

    loading.classList.add("hidden");
    resultSection.classList.remove("hidden");

    result.innerHTML = data.itinerary
      .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")
      .replace(/\*/g, "•");

    resultSection.scrollIntoView({ behavior: "smooth" });
  });
}

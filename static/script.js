let map = L.map('map').setView([23.8103, 90.4125], 7);

L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png").addTo(map);

function getLocation() {
  navigator.geolocation.getCurrentPosition(pos => {
    let lat = pos.coords.latitude;
    let lon = pos.coords.longitude;
    fetchData(lat, lon);
    map.setView([lat, lon], 10);
  });
}

function fetchData(lat, lon) {
  fetch(`/api/weather?lat=${lat}&lon=${lon}`)
    .then(res => res.json())
    .then(data => {
      document.getElementById("info").innerHTML = `
        <h2>Weather</h2>
        <p>Max: ${data.daily.temperature_2m_max[0]}°C, Min: ${data.daily.temperature_2m_min[0]}°C</p>
      `;
    });
}
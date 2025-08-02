let bugList = document.getElementById("bugList");
let bugForm = document.getElementById("bugForm");

bugForm.addEventListener("submit", function (e) {
  e.preventDefault();
  const title = document.getElementById("bugTitle").value;
  const status = document.getElementById("bugStatus").value;
  addBug(title, status);
  bugForm.reset();
});

function addBug(title, status) {
  const li = document.createElement("li");
  li.innerHTML = `<strong>${title}</strong> - ${status}
    <button onclick="deleteBug(this)">Delete</button>`;
  bugList.appendChild(li);
}

function deleteBug(btn) {
  btn.parentElement.remove();
}
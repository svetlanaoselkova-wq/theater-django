document.querySelectorAll('.seat:not(:disabled)').forEach(button => {
  button.addEventListener('click', () => {
    document.getElementById('id_row').value = button.dataset.row;
    document.getElementById('id_seat').value = button.dataset.seat;
    markSeat();
  });
});
function markSeat() {
  const row = document.getElementById('id_row'), seat = document.getElementById('id_seat');
  if (!row || !seat) return;
  document.querySelectorAll('.seat').forEach(b => b.classList.toggle('selected', b.dataset.row === row.value && b.dataset.seat === seat.value && !b.disabled));
}
document.querySelectorAll('#id_row, #id_seat').forEach(e => e.addEventListener('change', markSeat));
markSeat();

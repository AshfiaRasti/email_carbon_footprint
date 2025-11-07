document.getElementById('calc').addEventListener('click', function() {
  const sent = parseFloat(document.getElementById('sent').value) || 0;
  const received = parseFloat(document.getElementById('received').value) || 0;
  const attachments = parseFloat(document.getElementById('attachments').value) || 0;
  const mb = parseFloat(document.getElementById('mb').value) || 0;

  const CO2_PER_EMAIL = 4.0; //

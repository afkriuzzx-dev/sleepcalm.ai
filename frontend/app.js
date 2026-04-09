const state = {
  token: localStorage.getItem('sleepcalm_token') || '',
  role: localStorage.getItem('sleepcalm_role') || 'guest',
  fullName: localStorage.getItem('sleepcalm_name') || 'Guest',
  lastReply: '',
};

const $ = (id) => document.getElementById(id);

function headers() {
  const h = { 'Content-Type': 'application/json' };
  if (state.token) h['Authorization'] = `Bearer ${state.token}`;
  return h;
}

function setSession(auth) {
  state.token = auth.access_token;
  state.role = auth.role;
  state.fullName = auth.full_name;
  localStorage.setItem('sleepcalm_token', auth.access_token);
  localStorage.setItem('sleepcalm_role', auth.role);
  localStorage.setItem('sleepcalm_name', auth.full_name);
  refreshSessionUI();
}

function clearSession() {
  state.token = '';
  state.role = 'guest';
  state.fullName = 'Guest';
  localStorage.removeItem('sleepcalm_token');
  localStorage.removeItem('sleepcalm_role');
  localStorage.removeItem('sleepcalm_name');
  refreshSessionUI();
}

function refreshSessionUI() {
  $('sessionInfo').innerText = state.token ? `${state.fullName} (${state.role})` : 'Not logged in';
}

async function api(path, options = {}) {
  const res = await fetch(path, { ...options, headers: { ...headers(), ...(options.headers || {}) } });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || 'Request failed');
  return data;
}

function switchTab(tab) {
  document.querySelectorAll('.tab').forEach(el => el.classList.remove('active'));
  document.querySelectorAll('.nav-btn').forEach(el => el.classList.remove('active'));
  $(`tab-${tab}`).classList.add('active');
  document.querySelector(`[data-tab="${tab}"]`).classList.add('active');
}

document.querySelectorAll('.nav-btn').forEach(btn => btn.addEventListener('click', () => switchTab(btn.dataset.tab)));
$('logoutBtn').addEventListener('click', clearSession);

$('signupBtn').addEventListener('click', async () => {
  try {
    const data = await api('/api/auth/signup', {
      method: 'POST',
      body: JSON.stringify({
        full_name: $('signupName').value,
        email: $('signupEmail').value,
        password: $('signupPassword').value,
      })
    });
    setSession(data);
    alert('Account created');
  } catch (e) { alert(e.message); }
});

$('loginBtn').addEventListener('click', async () => {
  try {
    const data = await api('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email: $('loginEmail').value, password: $('loginPassword').value })
    });
    setSession(data);
    alert('Logged in');
  } catch (e) { alert(e.message); }
});

$('saveProfileBtn').addEventListener('click', async () => {
  try {
    await api('/api/profile', {
      method: 'POST',
      body: JSON.stringify({
        sleep_hours: $('sleepHours').value,
        issue_type: $('issueType').value,
        bedtime: $('bedtime').value,
        wake_time: $('wakeTime').value,
        caffeine: $('caffeine').value,
        stress_level: $('stressLevel').value,
        notes: $('profileNotes').value,
        language: $('languageSelect').value,
      })
    });
    alert('Profile saved');
  } catch (e) { alert(e.message); }
});

function pushMessage(text, role) {
  const div = document.createElement('div');
  div.className = `msg ${role}`;
  div.textContent = text;
  $('chatBox').appendChild(div);
  $('chatBox').scrollTop = $('chatBox').scrollHeight;
}

$('sendChatBtn').addEventListener('click', async () => {
  const message = $('chatInput').value.trim();
  if (!message) return;
  pushMessage(message, 'user');
  $('chatInput').value = '';
  try {
    const data = await api('/api/chat', {
      method: 'POST',
      body: JSON.stringify({ message, language: $('languageSelect').value })
    });
    state.lastReply = data.reply;
    pushMessage(data.reply, 'bot');
  } catch (e) { pushMessage(`Error: ${e.message}`, 'bot'); }
});

$('loadPlanBtn').addEventListener('click', async () => {
  try {
    const data = await api('/api/plans/today');
    $('planBox').innerHTML = `<p>${data.summary}</p><ol>${data.routine.map(x => `<li>${x}</li>`).join('')}</ol><p class="muted">${data.emergency_note}</p>`;
  } catch (e) { $('planBox').innerText = e.message; }
});

$('handoffBtn').addEventListener('click', async () => {
  try {
    const data = await api('/api/care/handoff', {
      method: 'POST',
      body: JSON.stringify({ severity: $('careSeverity').value, summary: $('careSummary').value })
    });
    alert(`Ticket created: ${data.ticket_id}`);
  } catch (e) { alert(e.message); }
});

$('loadTicketsBtn').addEventListener('click', async () => {
  try {
    const data = await api('/api/care/tickets');
    $('ticketsBox').innerHTML = data.map(t => `<div class="card"><strong>#${t.id}</strong><div>${t.severity} · ${t.status}</div><div>${t.summary}</div></div>`).join('');
  } catch (e) { $('ticketsBox').innerText = e.message; }
});

$('checkoutBtn').addEventListener('click', async () => {
  try {
    const data = await api('/api/billing/checkout', { method: 'POST' });
    $('billingBox').innerHTML = `<p>Mode: ${data.mode}</p><a href="${data.checkout_url}" target="_blank">Open checkout</a>`;
  } catch (e) { $('billingBox').innerText = e.message; }
});

$('loadMetricsBtn').addEventListener('click', async () => {
  try {
    const data = await api('/api/admin/metrics');
    $('metricsBox').textContent = JSON.stringify(data, null, 2);
  } catch (e) { $('metricsBox').textContent = e.message; }
});

$('speakBtn').addEventListener('click', () => {
  if (!state.lastReply) return;
  const utter = new SpeechSynthesisUtterance(state.lastReply);
  utter.lang = $('languageSelect').value === 'hi' ? 'hi-IN' : 'en-US';
  speechSynthesis.speak(utter);
});

$('voiceBtn').addEventListener('click', () => {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    alert('Speech recognition not supported in this browser');
    return;
  }
  const recog = new SpeechRecognition();
  recog.lang = $('languageSelect').value === 'hi' ? 'hi-IN' : 'en-US';
  recog.onresult = (event) => { $('chatInput').value = event.results[0][0].transcript; };
  recog.start();
});

refreshSessionUI();

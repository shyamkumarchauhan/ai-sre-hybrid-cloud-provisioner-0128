const form = document.getElementById('provision-form');
const outputDiv = document.getElementById('output');

// State management object
const state = {
  cloud: 'aws',
  region: '',
  count: 1,
  output: ''
};

// Update output display
function updateOutput(msg) {
  state.output += msg + '\n';
  outputDiv.textContent = state.output;
  outputDiv.scrollTop = outputDiv.scrollHeight;
}

// Handle form submission
form.addEventListener('submit', (e) => {
  e.preventDefault();
  state.cloud = form.cloud.value;
  state.region = form.region.value.trim();
  state.count = parseInt(form.count.value, 10);

  // Input validation
  if (!state.region) {
    alert('Region or vSphere server address is required');
    return;
  }
  if (!(state.count > 0 && state.count <= 10)) {
    alert('Count must be between 1 and 10');
    return;
  }

  state.output = '';
  updateOutput(`Starting provisioning on ${state.cloud.toUpperCase()} in ${state.region}...`);
  simulateProvisioning();
});

// Simulated provisioning to show progress
function simulateProvisioning() {
  let i = 1;
  let total = state.count;

  const intervalId = setInterval(() => {
    if (i > total) {
      updateOutput(`Provisioning complete for ${total} instances.`);
      clearInterval(intervalId);
      return;
    }
    updateOutput(`Provisioning instance ${i} of ${total}...`);
    i++;
  }, 1000);
}

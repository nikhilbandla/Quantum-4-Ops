from google.colab import userdata
from qiskit import QuantumCircuit
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_ibm_runtime import SamplerV2 as Sampler

# 1. Retrieve the token from Colab Secrets
ibm_token = userdata.get('IBM_QUANTUM_TOKEN')

# 2. Authenticate and initialize the service
QiskitRuntimeService.save_account(channel="ibm_quantum_platform", token=ibm_token, overwrite=True)
service = QiskitRuntimeService()

# 3. Select the least busy real quantum hardware
backend = service.least_busy(simulator=False, operational=True)
print(f"Selected backend: {backend.name}")

# 4. Create a 3-qubit quantum circuit (GHZ State)
qc = QuantumCircuit(3)
qc.h(0)           # Apply Hadamard gate to put qubit 0 in superposition
qc.cx(0, 1)       # Entangle qubit 0 and 1
qc.cx(1, 2)       # Entangle qubit 1 and 2
qc.measure_all()  # Measure all 3 qubits

# 5. Transpile the circuit for the specific backend's architecture
pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
isa_circuit = pm.run(qc)

# 6. Execute the circuit using the Sampler primitive
# 6. Execute the circuit using the Sampler primitive with custom shots
sampler = Sampler(mode=backend)
job = sampler.run([isa_circuit], shots=1024)
print(f"Job successfully submitted! Job ID: {job.job_id()}")

# 7. Retrieve and print the results
result = job.result()
pub_result = result[0]

counts = pub_result.data.meas.get_counts()
print(f"Measurement counts: {counts}")

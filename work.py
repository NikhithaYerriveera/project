# quantum_gates_demo_single_bloch.py
# Quantum Gate Demo: apply Pauli-X, Hadamard, or CNOT gate and display Bloch sphere + histogram

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, partial_trace
from qiskit.visualization import plot_bloch_multivector, plot_histogram
import matplotlib.pyplot as plt

def main():
    print("=== Quantum Gate Simulation Demo ===\n")

    # Using 2 qubits
    num_qubits = 2
    print(f"Using {num_qubits} qubits: 0 and 1\n")

    qc = QuantumCircuit(num_qubits)

    # Step 1: Choose qubit
    while True:
        try:
            qubit = int(input("Select qubit to apply gate (0 or 1): "))
            if qubit in [0, 1]:
                break
            print("Enter 0 or 1 only.")
        except ValueError:
            print("Enter a valid number (0 or 1).")

    # Step 2: Choose gate
    print("\nAvailable gates:")
    print("1. Pauli-X (X)")
    print("2. Hadamard (H)")
    print("3. CNOT (control=0, target=1)")

    while True:
        try:
            gate_choice = int(input("Select gate to apply (1-3): "))
            if gate_choice in [1, 2, 3]:
                break
            print("Enter a number between 1 and 3.")
        except ValueError:
            print("Enter a valid number (1-3).")

    # Step 3: Apply selected gate
    if gate_choice == 1:
        qc.x(qubit)
        print(f"Pauli-X applied on qubit {qubit}")
    elif gate_choice == 2:
        qc.h(qubit)
        print(f"Hadamard applied on qubit {qubit}")
    elif gate_choice == 3:
        qc.cx(0, 1)
        print("CNOT applied: control=0, target=1")

    # Step 4: Display circuit
    print("\n--- Quantum Circuit ---")
    print(qc.draw())

    # Step 5: Compute statevector
    state = Statevector.from_instruction(qc)

    # Step 6: Get reduced state of the selected qubit
    reduced_state = partial_trace(state, [1 - qubit])

    # Step 7: Display Bloch sphere for selected qubit
    try:
        plot_bloch_multivector(reduced_state)
        plt.title(f"Bloch Sphere of Qubit {qubit}")
        plt.show()
    except Exception as e:
        print("Could not plot Bloch sphere:", e)

    # Step 8: Simulate measurement counts
    probabilities = abs(state.data) ** 2
    counts = {}
    for i, p in enumerate(probabilities):
        key = format(i, "02b")  # 2 qubits
        counts[key] = int(p * 1024)

    print("\n--- Simulated Measurement Counts ---")
    print(counts)

    # Step 9: Plot histogram
    try:
        plot_histogram(counts)
        plt.title("Measurement Histogram")
        plt.tight_layout()
        plt.show()
    except Exception as e:
        print("Could not plot histogram:", e)

if __name__ == "__main__":
    main()

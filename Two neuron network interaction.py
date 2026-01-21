import matplotlib.pyplot as plt

# Initial neuron activity
neuron1 = 0
neuron2 = 0

# Store activity over time
activity1 = []
activity2 = []

for _ in range(100):
    # Neuron 1 receives constant input
    neuron1 += 1

    # Neuron 2 is influenced by neuron 1
    neuron2 += 0.5 * neuron1

    activity1.append(neuron1)
    activity2.append(neuron2)

plt.plot(activity1, label="Neuron 1")
plt.plot(activity2, label="Neuron 2")
plt.legend()
plt.title("Two Neuron Network Interaction")
plt.show()

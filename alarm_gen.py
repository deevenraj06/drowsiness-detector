import wave, struct, math

filename = 'alarm.wav'
freq = 1000
duration = 3
volume = 32767
sample_rate = 44100
n_samples = sample_rate * duration

with wave.open(filename, 'w') as f:
    f.setnchannels(1)
    f.setsampwidth(2)
    f.setframerate(sample_rate)
    for i in range(n_samples):
        value = int(volume * math.sin(2 * math.pi * freq * i / sample_rate))
        f.writeframes(struct.pack('<h', value))

print('alarm.wav created successfully!')
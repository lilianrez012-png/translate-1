import sounddevice as sd

devices = sd.query_devices()

for i in range(len(devices)):
    device = devices[i]
    if device["max_input_channels"] > 0:
        print("ID:", i)
        print("name:", device["name"])
        print("Каналы:", device["max_input_channels"])
        print("Sample Rate:", device["default_samplerate"])
        print("**********")

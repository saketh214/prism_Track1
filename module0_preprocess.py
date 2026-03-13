import os
import sys
import glob
import numpy as np
import librosa
from scipy.io import wavfile
# from scipy.signal import butter, lfilter   # Not used (band-pass disabled)
from tqdm import tqdm

TARGET_SR = 16000
TARGET_RMS = 0.1

# ---------------------------
# Optional preprocessing steps
# ---------------------------

# def remove_dc_offset(signal):
# 	"""
# 	Removes DC bias from the waveform.
# 	Disabled because WavLM-based models are robust to DC offset.
# 	"""
# 	return signal - np.mean(signal)

# def bandpass_filter(signal, sr):
# 	"""
# 	Applies a speech band-pass filter (80–7600 Hz).
# 	Disabled because it slightly degraded DER in experiments.
# 	"""
# 	lowcut = 80
# 	highcut = 7600
# 	nyq = sr / 2
# 	low = lowcut / nyq
# 	high = highcut / nyq
# 	b, a = butter(2, [low, high], btype="band")
# 	return lfilter(b, a, signal)

# ---------------------------
# Main processing
# ---------------------------

def process_file(inp, out):
	# Load audio (resample + mono)
	audio, _ = librosa.load(inp, sr=TARGET_SR, mono=True)

	# RMS normalization (enabled)
	rms = np.sqrt(np.mean(audio ** 2) + 1e-9)
	if rms > 0:
		audio = audio * (TARGET_RMS / rms)

	# Optional DC correction (disabled)
	# audio = remove_dc_offset(audio)

	# Optional band-pass filtering (disabled)
	# audio = bandpass_filter(audio, TARGET_SR)

	# Clip to valid range and save
	audio = np.clip(audio, -1.0, 1.0)
	audio_int16 = (audio * 32767).astype(np.int16)
	wavfile.write(out, TARGET_SR, audio_int16)

def main():
	in_dir = sys.argv[1]
	out_dir = sys.argv[2]
	os.makedirs(out_dir, exist_ok=True)

	wavs = sorted(glob.glob(os.path.join(in_dir, "*.wav")))
	print(f"Preprocessing {len(wavs)} files (RMS only)")

	for w in tqdm(wavs):
		out = os.path.join(out_dir, os.path.basename(w))
		process_file(w, out)

if __name__ == "__main__":
	main()
import sys

SHORT_TH = 0.3   # seconds

def read_rttm(path):
	segs = []
	with open(path) as f:
		for line in f:
			p = line.strip().split()
			if p[0] != "SPEAKER":
				continue
			file_id = p[1]
			start = float(p[3])
			dur = float(p[4])
			spk = p[7]
			segs.append([file_id, start, start + dur, spk])
	return segs

def write_rttm(segs, path):
	with open(path, "w") as f:
		for fid, s, e, spk in segs:
			f.write(
				f"SPEAKER {fid} 1 {s:.3f} {e - s:.3f} <NA> <NA> {spk} <NA> <NA>\n"
			)

def fix_labels(segs):
	segs.sort(key=lambda x: x[1])  # sort by time
	out = segs[:]

	for i in range(1, len(segs) - 1):
		prev = segs[i - 1]
		curr = segs[i]
		next_ = segs[i + 1]

		dur = curr[2] - curr[1]

		if dur < SHORT_TH:
			if prev[3] == next_[3] and curr[3] != prev[3]:
				out[i][3] = prev[3]

	return out

if __name__ == "__main__":
	in_rttm = sys.argv[1]
	out_rttm = sys.argv[2]

	segs = read_rttm(in_rttm)
	fixed = fix_labels(segs)
	write_rttm(fixed, out_rttm)
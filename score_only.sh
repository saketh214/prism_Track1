#!/bin/bash

############### Paths
data_dir_path="data_directory"
dir_containing_files="data"
rttm_dir="rttm"
gen_rttm_dir="$data_dir_path/gen_rttm"
score_dir="$data_dir_path/score"

############### Safety checks
if [ ! -d "$gen_rttm_dir" ]; then
	echo "ERROR: Generated RTTM directory not found: $gen_rttm_dir"
	exit 1
fi

if [ ! -d "$data_dir_path/$dir_containing_files/$rttm_dir" ]; then
	echo "ERROR: Reference RTTM directory not found"
	exit 1
fi

############### Prepare scoring directory
mkdir -p "$score_dir"

ref_rttm="$score_dir/ref_all.rttm"
gen_rttm="$score_dir/gen_all.rttm"

cat "$data_dir_path/$dir_containing_files/$rttm_dir"/*.rttm > "$ref_rttm"
cat "$gen_rttm_dir"/*.rttm > "$gen_rttm"

############### Run scoring
python DiariZen/dscore/score.py \
	-r "$ref_rttm" \
	-s "$gen_rttm" \
	--collar 0.25 \
	> "$score_dir/final_score.out" \
	2> "$score_dir/final_score.err"

############### Pretty print (baseline-style output)
der=$(grep OVERALL "$score_dir/final_score.out" | awk '{print $4}')

echo "SCORING ...."
echo "************************************************"
echo ""
printf "              OVERALL DER = %s                \n" "$der"
echo ""
echo "************************************************"
echo "Error and results file present at $score_dir"

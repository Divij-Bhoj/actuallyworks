#!/bin/bash
# Runs inside the container. Each input is copied to a scratch folder, then the tool's documented
# command runs on it REPEATS times. Only the wall clock, the exit code and the output are recorded.
set -u
mkdir -p /out/_log /scratch
export FRESH=/fresh   # an empty folder for every run, so one input's files can never be mistaken for another's
printf 'case\trun\tms\texit\n' > /out/_times.tsv
while IFS= read -r case; do
  name="${case%.*}"; [ -d "/in/$case" ] && name="$case"
  export OUT="/out/$name.$EXT" CASE="$name"
  for i in $(seq 1 "$REPEATS"); do
    rm -rf /scratch/* /fresh "$OUT"; mkdir -p /fresh; cp -r "/in/$case" /scratch/; export IN="/scratch/$case"
    cd /scratch
    start=$(date +%s%N)
    timeout -k 5 "$LIMIT" bash /harness/run.sh > "/out/_log/$name.txt" 2>&1 < /dev/null
    code=$?
    printf '%s\t%s\t%s\t%s\n' "$name" "$i" "$(( ($(date +%s%N) - start) / 1000000 ))" "$code" >> /out/_times.tsv
    [ "$code" -ne 0 ] && break
  done
done < /harness/cases.txt
chmod -R a+rwX /out/* 2>/dev/null; exit 0

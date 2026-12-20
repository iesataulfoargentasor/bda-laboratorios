#!/usr/bin/env bash
set -euo pipefail
cd /practicas
tmp=$(mktemp -d)
base=/aula/$(basename "$tmp")
echo "Guarda esta ruta HDFS en tu parte de trabajo: $base"
hdfs dfs -mkdir -p "$base"
case "$1" in
  ut2-*)
    hdfs dfs -put reservas.csv "$base/"
    hdfs fsck "$base/reservas.csv" -files -blocks -locations
    yarn node -list
    mapred streaming -D mapreduce.job.reduces=1 \
      -files mapper_noches.py,reducer_noches.py \
      -input "$base/reservas.csv" -output "$base/salida" \
      -mapper 'python3 mapper_noches.py' -reducer 'python3 reducer_noches.py'
    hdfs dfs -cat "$base/salida/part-*" > "$tmp/noches.tsv"
    python3 comprobar_noches.py reservas.csv "$tmp/noches.tsv"
    ;;
  ut3-integridad)
    sha256sum aprobado.csv candidato.csv
    hdfs dfs -put aprobado.csv candidato.csv "$base/"
    timeout 120 hdfs dfs -setrep -w 2 "$base/aprobado.csv"
    hdfs fsck "$base" -files -blocks -locations
    for f in aprobado candidato; do
      hdfs dfs -checksum "$base/$f.csv"
      hdfs dfs -get "$base/$f.csv" "$tmp/$f.csv"
      cmp "$f.csv" "$tmp/$f.csv"
      awk -F, 'NR>1 {s+=$4} END {print FILENAME, NR-1, s; if (NR!=21 || s!=objetivo) exit 1}' objetivo=$([ "$f" = aprobado ] && echo 62 || echo 68) "$tmp/$f.csv"
    done
    hdfs dfs -mkdir "$base/recuperado"
    hdfs dfs -cp "$base/aprobado.csv" "$base/recuperado/"
    hdfs dfs -cat "$base/recuperado/aprobado.csv" | cmp aprobado.csv -
    ;;
  ut3-migracion)
    hdfs dfs -put aprobado.csv "$base/"
    hadoop distcp "hdfs://namenode:8020$base" "hdfs://destino:8020$base"
    hdfs dfs -cat "hdfs://destino:8020$base/aprobado.csv" | cmp aprobado.csv -
    hadoop distcp "hdfs://destino:8020$base" "hdfs://namenode:8020$base/recuperado"
    hdfs dfs -cat "$base/recuperado/aprobado.csv" | cmp aprobado.csv -
    ;;
esac
echo "Comprobación correcta en $base"

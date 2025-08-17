#!/usr/bin/env bash
set -e
echo "[start.sh] Booting Mapora backend..."

# 可選：自動下載 OpenVINO 模型（MODEL_URL 指向 zip/tgz）
if [ -n "${MODEL_URL}" ] && [ ! -f "tinyllama-ov/openvino_model.xml" ]; then
  mkdir -p tinyllama-ov
  echo "[start.sh] Downloading model from ${MODEL_URL} ..."
  curl -L "${MODEL_URL}" -o /tmp/model_pkg
  # 嘗試解壓（zip or tar.gz）
  unzip -o /tmp/model_pkg -d tinyllama-ov || tar -xzf /tmp/model_pkg -C tinyllama-ov || true
fi

exec uvicorn backend:app --host 0.0.0.0 --port "${PORT:-8000}"

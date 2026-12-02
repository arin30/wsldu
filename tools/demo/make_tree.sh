#!/bin/sh
# Build a fake home folder for screenshots: tools/demo/make_tree.sh /tmp/demo
set -eu
D="${1:?target dir}/home/alex"
mk() { mkdir -p "$(dirname "$D/$1")"; fallocate -l "$2" "$D/$1"; }
for p in shop-frontend admin-dashboard landing-2023 old-prototype; do
  for i in 1 2 3 4 5 6; do mk "projects/$p/node_modules/pkg$i/dist/bundle.js" "$((i * 23))M"; done
  mk "projects/$p/src/index.ts" 40K
done
mk projects/ml-experiments/.venv/lib/python3.12/site-packages/torch/lib/libtorch_cuda.so 1400M
touch projects/ml-experiments/.venv/pyvenv.cfg 2>/dev/null || touch "$D/projects/ml-experiments/.venv/pyvenv.cfg"
mk projects/ml-experiments/data/train.parquet 800M
mk projects/rust-cli/target/debug/deps/librust_cli.rlib 600M
touch "$D/projects/rust-cli/Cargo.toml"
mk Downloads/ubuntu-24.04-desktop-amd64.iso 900M
mk Downloads/dataset-backup.tar.gz 350M
mk .cache/pip/http/wheels.bin 420M
mk .cache/ms-playwright/chromium-1140/chrome 380M
mk .npm/_cacache/content/blob 260M
mk .cargo/registry/cache/index.crate 300M
mk .vscode-server/bin/old-commit/node 120M

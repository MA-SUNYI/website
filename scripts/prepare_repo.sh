#!/usr/bin/env bash
# 稳定的仓库准备脚本：解决 GitHub clone 间歇性 GnuTLS 失败问题
# 用法: bash prepare_repo.sh <目标目录>
set -uo pipefail

REPO_DIR="${1:-/root/.codebuddy/artifact/repos/website}"
REPO_SLUG="MA-SUNYI/website"
mkdir -p "$(dirname "$REPO_DIR")"
cd "$(dirname "$REPO_DIR")" || exit 1

# 全局强制 HTTP/1.1，绕开 HTTP/2 的 TLS 协商问题
git config --global http.version HTTP/1.1
git config --global credential.helper '!gh auth git-credential'

if [ -d "$REPO_DIR/.git" ]; then
  echo "[prepare] 已有仓库，fetch + reset"
  cd "$REPO_DIR" || exit 1
  for i in 1 2 3 4 5; do
    if git fetch origin && git reset --hard origin/master; then
      echo "[prepare] OK: $(git log --oneline -1)"
      exit 0
    fi
    echo "[prepare] fetch 失败，重试 $i"
    sleep 10
  done
  echo "[prepare] fetch 全部失败" >&2
  exit 1
fi

echo "[prepare] 克隆 $REPO_SLUG -> $REPO_DIR"
rm -rf "$REPO_DIR"

# 策略 1: gh repo clone（实测最稳）
for i in 1 2 3; do
  if gh repo clone "$REPO_SLUG" "$REPO_DIR" 2>/dev/null && [ -d "$REPO_DIR/.git" ]; then
    echo "[prepare] gh clone 成功 (第 $i 次)"
    cd "$REPO_DIR" || exit 1
    git remote set-url origin "https://github.com/$REPO_SLUG.git"
    git log --oneline -1
    exit 0
  fi
  echo "[prepare] gh clone 失败，重试 $i"
  rm -rf "$REPO_DIR"
  sleep 10
done

# 策略 2: git clone + HTTP/1.1
for i in 1 2 3; do
  if git -c http.version=HTTP/1.1 clone "https://github.com/$REPO_SLUG.git" "$REPO_DIR" 2>/dev/null \
     && [ -d "$REPO_DIR/.git" ]; then
    echo "[prepare] git clone 成功 (第 $i 次)"
    cd "$REPO_DIR" || exit 1
    git remote set-url origin "https://github.com/$REPO_SLUG.git"
    git log --oneline -1
    exit 0
  fi
  echo "[prepare] git clone 失败，重试 $i"
  rm -rf "$REPO_DIR"
  sleep 10
done

# 策略 3: tarball 兜底（无 git 历史，够用来读文件；push 需另行处理）
echo "[prepare] 降级到 tarball 下载"
TMP_TGZ="$(dirname "$REPO_DIR")/repo_fallback.tar.gz"
if curl -sL --max-time 120 -o "$TMP_TGZ" \
   "https://codeload.github.com/$REPO_SLUG/tar.gz/refs/heads/master"; then
  mkdir -p "$REPO_DIR" && tar xzf "$TMP_TGZ" -C "$REPO_DIR" --strip-components=1 && rm -f "$TMP_TGZ"
  echo "[prepare] tarball 成功（只读模式）"
  ls "$REPO_DIR"/*.html | wc -l | xargs echo "[prepare] 页面数:"
  exit 0
fi

echo "[prepare] 所有克隆方式均失败" >&2
exit 1

#!/usr/bin/env bash
# Clear proxy variables to let pip reach PyPI directly
unset HTTP_PROXY HTTPS_PROXY ALL_PROXY NO_PROXY http_proxy https_proxy all_proxy no_proxy PIP_PROXY PIP_NO_PROXY

echo "Proxy-related environment variables cleared for this shell session."
echo "Now re-run: pip install -r requirements.txt"

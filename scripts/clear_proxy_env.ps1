# Clear proxy variables to let pip reach PyPI directly in PowerShell
Get-ChildItem env:*proxy* | ForEach-Object { Remove-Item "env:$($_.Name)" -ErrorAction SilentlyContinue }
Write-Host "Proxy-related environment variables cleared for this PowerShell session."
Write-Host "Now re-run: pip install -r requirements.txt"

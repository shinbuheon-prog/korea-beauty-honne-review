# 사업개요 PDF 빌드 — overview_kr.html을 헤드리스 Chrome으로 직접 인쇄(고품질, 디자인 유지)
# PPTX→PDF(LibreOffice) 대신 이 방식을 사용. 사용법:  powershell -File _build_overview_pdf.ps1
$ErrorActionPreference = "Stop"
$root  = $PSScriptRoot
$html  = Join-Path $root "demo\overview_kr.html"
$out   = Join-Path $root "K-Beauty_속마음리뷰_사업개요_2026-06.pdf"
$port  = 8899

# Chrome 경로 자동 탐색
$chrome = @(
  "C:\Program Files\Google\Chrome\Application\chrome.exe",
  "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
  "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $chrome) { throw "Chrome/Edge를 찾을 수 없습니다." }

# 로컬 HTTP 서버 기동 (file:// 한글경로 이슈 회피)
$srv = Start-Process python -ArgumentList "-m","http.server",$port,"--directory",$root -PassThru -WindowStyle Hidden
Start-Sleep -Seconds 2
try {
  $url = "http://localhost:$port/demo/overview_kr.html"
  & $chrome --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=10000 --print-to-pdf="$out" $url
  Write-Host "saved: $out"
} finally {
  Stop-Process -Id $srv.Id -Force -ErrorAction SilentlyContinue
}

/**
 * K-Beauty Demo 共通設定
 *
 * 6/4 Yi Natsumi CEO MTG 결과 반영. GAS Web App 통합용 글로벌 URL 설정.
 *
 * デプロイ手順:
 *   1. ~/Desktop/gas-projects/kbeauty-collector/README.md 참조
 *   2. Web App 배포 후 발급된 URL 을 아래 KBEAUTY_GAS_URL 에 설정
 *   3. demo/recruit_jp.html, curator_jp.html, curator_n15_jp.html, receipt_proof_jp.html
 *      에 <script src="config.js"></script> 추가 (head 部分)
 *
 * 미설정 시 (빈 문자열): 클라이언트 사이드 동작은 유지 (localStorage 백업)
 * 설정 시: 모든 응답이 Google Spreadsheet 에 자동 송신
 */
window.KBEAUTY_GAS_URL = ""; // 예: "https://script.google.com/macros/s/AKfyc.../exec"

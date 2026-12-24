/**
 * Zero-cost anonymous Google Apps Script collector for Study 3 survey_app/index.html.
 * Setup:
 *   1. Create a blank Google Sheet named "Study3_Anonymous_Responses".
 *   2. Extensions -> Apps Script -> paste this file -> Deploy -> New deployment -> Web app
 *      (Execute as: Me; Who has access: Anyone).
 *   3. Paste the Web App URL into COLLECTOR_ENDPOINT in index.html.
 *   4. Privacy: NEVER logs IP address, email, or browser fingerprint.
 */
const HEADERS = [
  "submitted_at_utc", "study", "consent", "age_18plus", "duration_sec", "lang",
  "auth_deepfake", "pj_respectful", "vgen_female", "mc1", "mc2", "mc1_pass", "mc2_pass", "ac1", "ac1_pass",
  "rep_1", "rep_2", "rep_3", "blm_1", "blm_2", "blm_3", "perceived_seriousness",
  "shame_1", "shame_2", "shame_3", "shame", "informal_help", "platform_takedown",
  "legit_1", "legit_2", "legit_3", "legit_4", "police_legitimacy",
  "pmt_1", "pmt_2", "pmt_3", "pmt_4", "pmt_efficacy",
  "lrat_1", "lrat_2", "lrat_3", "lrat_4", "lrat_exposure",
  "law_aware", "know_victim", "age_band", "resp_gender", "division", "setting", "edu_status"
];

function doPost(e) {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(HEADERS);
  }
  const obj = JSON.parse(e.postData.contents);
  const row = HEADERS.map((k) => (obj[k] !== undefined && obj[k] !== null ? obj[k] : ""));
  sheet.appendRow(row);
  return ContentService
    .createTextOutput(JSON.stringify({ status: "ok" }))
    .setMimeType(ContentService.MimeType.JSON);
}

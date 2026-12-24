# Can Anyone Send Email as a Bangladeshi Bank? A Passive, Multi-Sector Census of Email-Authentication and Web-Transport Security in Bangladesh

**Preprint Manuscript (Round 1, Regional Benchmark, 30-Domain QC & Round 2 Complete).** Pre-registered on OSF (`https://osf.io/ma79c`, 3 December 2026). All results are reported solely in aggregate; no institution is named for a weakness (Protocol §9).

**Ahnaf Akif**¹,²  
¹ University of Dhaka, Dhaka, Bangladesh · ² United International University (UIU), Dhaka, Bangladesh  
ORCID: https://orcid.org/0009-0007-9367-8214 · Email: aakif2530023@mscse.uiu.ac.bd

---

## Highlights

- First pre-registered passive census of 322 Bangladeshi banks, MFS, govt, and universities.
- 51.8% of domestic institutions are spoofable (100% unchanged after 22 days, κ = 1.00).
- Universities (79.6%) and MFS (45.5%) face far higher spoofing risk than govt (12.5%).
- Google/Microsoft mail alone did not lower spoofing odds (aOR = 1.45, *p* = 0.34).
- 47.9% of reporting domains route DMARC telemetry outside Bangladesh (UK/US led).

---

## Abstract

**Background.** Mobile financial services (MFS), banks, government ministries, and universities in Bangladesh are frequent targets of phishing and impersonation, yet empirical evidence on whether their domains can be spoofed by email remains limited to government DMARC reporting data and small, active web scans.

**Methods.** We conducted a pre-registered, strictly passive census of 322 Bangladeshi institutions (313 domestic: 52 banks, 11 MFS/payment service providers, 58 ministries/divisions, 30 national agencies, 49 public universities, 113 private universities; plus 9 foreign banks analysed separately) and a matched regional benchmark of 104 institutions across India, Pakistan, Sri Lanka, and Nepal (26 per country), alongside 26 matched Bangladeshi institutions. Using public DNS lookups via two resolvers (1.1.1.1 and 8.8.8.8), one ordinary HTTPS/HTTP request, and TLS 1.0/1.1 handshake probes, we classified a domain as *spoofable* if it lacked a single syntactically valid DMARC record with `p=quarantine` or `p=reject` and `pct=100` (with strict `p=reject`-only and lenient `p=none` + SPF `-all` sensitivity definitions). Predictors of spoofability and composite email (0–10) and web (0–6) posture scores were modelled via Firth penalised logistic regression with profile-likelihood 95% confidence intervals, heteroskedasticity-robust (HC3) OLS, and ordinal logistic regression.

**Results.** Overall, **51.8%** of domestic institutions (162/313; 95% CI 46.2%–57.2%) had spoofable primary email domains (`73.2%` strict; `47.9%` lenient; `53.4%` when including website and alternate domains). Spoofability varied sharply across sectors ($\chi^2 = 111.87$, $p < 0.0001$, Cramér's $V = 0.598$): lowest in government ministries (`12.1%`, 7/58) and agencies (`13.3%`, 4/30), moderate in banks (`32.7%`, 17/52) and MFS providers (`45.5%`, 5/11), and highest in public (`77.6%`, 38/49) and private (`80.5%`, 91/113) universities. Financial institutions had substantially lower odds of being spoofable than universities (unadjusted OR = `0.14`, 95% CI `0.07–0.27`; adjusted Firth OR = `0.15`, 95% PL-CI `0.08–0.30`, $p < 0.0001$). Contrary to expectations, using a large managed email provider (Google or Microsoft) did not reduce adjusted spoofability compared with self-hosted mail (aOR = `1.45`, 95% PL-CI `0.67–3.04`, $p = 0.3383$), and private vs. public ownership showed no significant difference within sectors. Among the 54.0% (169/313) of domains publishing DMARC reporting addresses, **47.9%** (81/169) sent reports outside Bangladesh. On the matched regional benchmark, Bangladesh (`26.9%`, 7/26) was comparable to India (`23.1%`) and Pakistan (`30.8%`) and lower than Nepal (`50.0%`) and Sri Lanka (`53.8%`), with central and top commercial banks matching India and Pakistan at `9.1%` spoofable (regional median excluding Bangladesh: `18.2%`). In a pre-registered Round 2 repeat census 22 days later (`25 December 2026`, *n* = 313 domestic), primary spoofability was **100.0% unchanged** (Cohen's $\kappa = 1.000$, McNemar exact $p = 1.0000$; `0` improvements, `0` regressions).

**Conclusions.** Half of Bangladesh's core public-facing institutions remain vulnerable to exact-domain email spoofing, with acute exposure in higher education and non-trivial gaps remaining among banks and MFS providers. Policy enforcement—particularly transitioning `p=none` records to `p=quarantine`/`p=reject` on managed university mail and closing gaps in financial services—offers high-leverage protection without new infrastructure.

**Keywords:** email authentication; DMARC; SPF; DKIM; TLS; Bangladesh; South Asia; passive measurement; cybercrime prevention

---

## 1. Introduction

Email impersonation remains a primary delivery vector for phishing, business email compromise, and social-engineering fraud. In Bangladesh, rapid digital adoption—reaching **137.81 million internet subscriptions** (approximately 79% population penetration) by September 2026 according to BTRC data, alongside mobile financial services (MFS) processing **Tk 21.83 trillion across 9.58 billion transactions** in 2025 with over 250 million registered accounts per Bangladesh Bank—has expanded the surface for brand impersonation targeting banks, MFS providers, government agencies, and universities. Despite recurring phishing and fraud incidents, empirical knowledge of how well Bangladeshi institutions authenticate their email and encrypt their web traffic remains fragmented.

Prior technical security research in Bangladesh has largely relied on active vulnerability scanning of small convenience samples (typically 20–40 websites), leaving open legal and ethical questions under domestic cyber legislation and preventing systematic, repeatable national baselines (Masum et al., 2022; Rifat et al., 2023; Dolon et al., 2024; Janny et al., 2025). On email authentication, the only empirical data for Bangladesh come from a global study of government domains by Cesar, Holz, and Jonker (2026), which examined DMARC adoption and reporting destinations across `.gov.bd` domains. No study has measured SPF, DKIM, and DMARC together across the non-governmental sectors most frequently impersonated in fraud—commercial banks, MFS providers, and universities—nor modelled organisational and infrastructure predictors of weak protection or benchmarked Bangladesh against neighbouring South Asian countries.

To address these gaps, we report the first pre-registered, strictly passive census of email authentication and web-transport security across Bangladesh's financial, government, and higher-education sectors ($N = 322$ institutions), paired with a matched regional benchmark across India, Pakistan, Sri Lanka, and Nepal ($N = 104$). Specifically, we answer five pre-registered research questions:

- **RQ1 (Prevalence):** What share of Bangladeshi institutional domains are *spoofable* overall, by sector, and by ownership within sector, and what share lack valid HTTPS, accept legacy TLS (1.0/1.1), lack HSTS, or lack DNSSEC?
- **RQ2 (Predictors):** Which organisational and infrastructure factors (sector group, public/private ownership, email provider, hosting network, domain type) predict domain spoofability and composite security posture scores?
- **RQ3 (Regional benchmark):** How does Bangladesh compare with India, Pakistan, Sri Lanka, and Nepal across matched central/commercial banks, ministries, and top universities?
- **RQ4 (Deferred exploratory link):** Pre-registered as an exploratory cross-tabulation against news-reported bank/MFS fraud (Paper 2); per Protocol §11 Deviations log (16 December 2026), RQ4 is deferred to Paper 2 pending completion of the full news corpus coding (`1,965` articles) so the present census remains self-contained.
- **RQ5 (Data sovereignty in DMARC reporting):** Where are DMARC aggregate (`rua`) and forensic (`ruf`) reports sent—within Bangladesh, to the US/UK, or elsewhere?

Based on regulatory oversight and operational capacity, we tested four pre-registered directional hypotheses: **H1**, financial-sector domains are less likely to be spoofable than university domains; **H2**, domains hosted on large managed email providers (Google, Microsoft) are less likely to be spoofable than self-hosted or local-provider mail; **H3**, private institutions are less likely to be spoofable than public institutions within the same sector; and **H4**, Bangladesh's spoofable share among its central bank and top commercial banks is not lower than the regional median.

---

## 2. Related Work

Existing Bangladeshi web-security studies have focused on active vulnerability assessment and penetration testing (e.g., Acunetix or OWASP ZAP scans) across small samples of ministries, financial sites, and universities, reporting high rates of TLS misconfiguration (`56%` in Moniruzzaman et al., 2019; `72%` in Dolon et al., 2024). By contrast, recent national measurement studies elsewhere follow strictly passive DNS and lightweight HTTP/TLS census designs—for example, Iraq's 103 higher-education domains (`90.3%` spoofable; Khalil & Alamori, 2026), the Maldives' 51 government and listed-company websites (Waheed & Alazab, 2026), and global ccTLD analyses (Maroofi et al., 2021; Karopoulos et al., 2022, 2023).

The closest prior work is Cesar et al. (2026), who analysed OpenINTEL DNS records for government domains across 301 ccTLDs (2024–2025). For Bangladesh, their study focused on `.gov.bd` DMARC reporting destinations, noting that roughly one-third of reporting `.gov.bd` domains routed failure reports to a US-based processor. Our study extends this line of work from government-only DMARC reporting to a multi-sector, multi-protocol census incorporating SPF, DKIM, DNSSEC, and web-transport security, multivariable regression modelling, and a matched South Asian benchmark.

---

## 3. Methodology

### 3.1 Study Design and Pre-Registration
This is a strictly passive, cross-sectional census with a planned repeat measurement 14–28 days later. The protocol (v1.0) was pre-registered on the Open Science Framework (`https://osf.io/ma79c`) on 3 December 2026 (18:28 Bangladesh time) prior to Round 1 data collection, with pre-registration code and frame state fixed at git commit `d1436d2`. All post-registration enhancements to the statistical analysis script (`measure/analyse.py`) are logged in the protocol deviations log (Protocol §11) without altering any pre-registered outcome definitions (`measure/outcomes.py`) or hypothesis tests.

### 3.2 Sampling Frame
On 27 November 2026, prior to registration, the scope was fixed to three core sectors spanning six sub-sectors (Protocol §4.1):
1. **Finance:** all scheduled banks (`FIN-BANK`, Bangladesh Bank list) and MFS/payment service providers (`FIN-MFS`, Bangladesh Bank PSD licence lists). Foreign banks operating in Bangladesh ($n = 9$) were placed in a separate analysis group (`foreign`) and reported separately from the domestic census ($n = 313$).
2. **Government:** ministries and divisions (`GOV-MIN`, national portal directory) and 30 named key national agencies (`GOV-AGY`, Protocol Appendix A).
3. **Higher Education:** public universities (`EDU-PUB`) and private universities (`EDU-PRV`) from the University Grants Commission (UGC) lists.

For **RQ3**, we constructed a matched regional benchmark (`frame_BENCH_v2.csv`) across **India, Pakistan, Sri Lanka, and Nepal** ($n = 26$ per country; $N = 104$): the central bank, 10 largest commercial banks by assets, 5 matched ministries (finance, home/interior, foreign affairs, ICT, health), and 10 top-ranked universities, matched against the identically selected 26 Bangladeshi institutions (`BD_MATCHED`).

Where an institution's official homepage or contact page published a separate organisational email domain (e.g., distinct from its website domain), we followed Protocol §4.3 by measuring both and treating the organisational mail domain (preferring one with an MX record) as primary for email outcomes, while retaining website spoofability (`spoofable_web_domain`) and combined domain spoofability (`any_domain_spoofable`, including alternate institutional domains) as sensitivity variables. Free webmail addresses (e.g., Gmail, Yahoo) in official contact details were recorded separately (`contact_uses_free_mail`). Frame-building observations (lapsed or wrongly listed domains, free webmail usage, invalid certificates) are documented descriptively in `observations.md`. The sampling frame was verified by the author against official regulator registries (`Bangladesh Bank`, `bangladesh.gov.bd`, `UGC`), and a stratified 20% frame-check template (`frame_check_20pct.xlsx`, `65` institutions) was archived for independent verification; because an external second-reviewer check was not completed prior to Round 1 (Protocol §11), frame accuracy rests on single-researcher audit and automated registry checks. In addition, an independent live DNS and HTTPS re-check of `30` randomly sampled domestic domains (`qc_30_domains.py`, Protocol §10) was conducted on 16 December 2026, showing **96.7% (`29/30`) agreement** with Round 1 on both primary spoofability and HTTPS certificate reachability.

### 3.3 Passive Measurement Procedure
Round 1 and the regional benchmark were executed on 3 December 2026, and Round 2 (repeat stability measurement across all `322` Bangladeshi institutions using the identical script and frame, Protocol §7.4) was executed on **25 December 2026** (`22` days after Round 1, within the pre-registered `14–28` day window), using `measure.py` from a residential network in Bangladesh:
- **DNS:** Queries for `MX`, apex `TXT` (SPF with recursive lookup expansion), `_dmarc.<domain>`, 30 common DKIM selectors (`<selector>._domainkey.<domain>`, Protocol Appendix B), `DS`/DNSSEC `AD` bit, `CAA`, `_mta-sts`, and `_smtp._tls` via two public resolvers (`1.1.1.1` and `8.8.8.8`), plus Team Cymru IP-to-ASN DNS lookups for web hosting classification (`bangladeshi_network`, `foreign_network`, `cdn_or_global_cloud`).
- **Web and TLS:** One ordinary `GET` request to `https://` and `http://` (following $\le 5$ redirects) to record certificate validity, HTTP-to-HTTPS redirection, and security headers (`HSTS`, `CSP`, `X-Frame-Options`, `X-Content-Type-Options`), plus single handshakes restricted to TLS 1.0 and TLS 1.1 to detect legacy TLS acceptance.
- **Safety boundaries:** No vulnerability scanning, port scanning, directory/path guessing, form submission, authentication attempts, or SMTP server probing took place.

### 3.4 Outcome Definitions and Predictors
Following Protocol §6 and `outcomes.py`:
- **Primary outcome (`spoofable`):** Binary. A domain is *protected* only if it publishes **exactly one syntactically valid DMARC record** (RFC 7489) with `p=quarantine` or `p=reject` and `pct` absent or equal to `100`. All other domains (missing, duplicate, syntactically invalid, `p=none`, or `pct < 100`) are *spoofable*.
- **Sensitivity variants:** *Strict* (`p=reject` with `pct=100` only protects); *Lenient* (`p=none` paired with SPF `-all` also counts as protected); *Website-only*; and *Any institutional domain*.
- **Secondary outcomes:** Email posture score (0–10, summing valid SPF, `-all`/`~all`, $\le 10$ lookups, valid DMARC, policy strength +1/+2, `pct=100`, `rua` set, DKIM detected, valid DNSSEC) and Web posture score (0–6, summing valid HTTPS cert, HTTP-to-HTTPS redirect, no legacy TLS, HSTS, CSP/frame protection, `X-Content-Type-Options: nosniff`). Note that DKIM detection via 30 common selectors represents a passive lower bound.

### 3.5 Statistical Analysis
All statistical analyses were performed in Python 3 using `analyse.py` (aggregated outputs only; zero institution names). Analysis scripts were developed with AI coding assistance (see the Generative AI declaration below) and verified via automated test suites (`test_outcomes.py`: 12/12 passing; `test_analyse.py`: 9/9 passing) and manual inspection. All figures were generated programmatically from measured empirical data using `matplotlib` (no generative AI image tools were used). Proportions are reported with **Wilson 95% confidence intervals**. Group differences were tested via Pearson's $\chi^2$ (with 20,000-replicate permutation $p$-values where any expected cell $< 5$) and Cramér's $V$, followed by pairwise two-sided Fisher's exact tests with **Holm–Bonferroni** adjustment and Newcombe hybrid-Wilson 95% CIs for risk differences. Bounded posture scores were compared across sector groups via Kruskal–Wallis $H$ tests with $\varepsilon^2$ effect sizes.

For **RQ2**, multicollinearity was assessed using both dummy-level VIFs and **Generalized VIF** ($\text{GVIF}^{1/(2\cdot df)}$; Fox & Monette, 1992). Because the full model including `domain_type` exhibited high collinearity (max dummy VIF = `18.02` $\ge 5$), the pre-registered reduced model omitting `domain_type` served as the primary model, with the full model reported as Sensitivity 1. Because ordinary maximum-likelihood logistic regression exhibited complete separation on `ownership_group[mixed/other]` ($n = 2$, 0 spoofable), we used **Firth penalised likelihood logistic regression** with **penalised profile-likelihood 95% CIs and likelihood-ratio test (LRT) $p$-values** (Heinze & Schemper, 2002). Model performance was evaluated using McFadden and Nagelkerke pseudo-$R^2$, AIC, ROC AUC (with 1,000-resample stratified bootstrap 95% CI), Brier score, and the Hosmer–Lemeshow goodness-of-fit test. Secondary models on `email_score` used OLS with **HC3 heteroskedasticity-robust standard errors** and **proportional-odds ordinal logistic regression** (`OrderedModel`). Six additional sensitivity models tested robustness to strict/lenient/any-domain definitions, excluding domains without `MX` records (`has_mx == True`), handling missing Team Cymru ASNs (`hosting` omitted and complete-case), and merging the separated `mixed` cell ($n=2$) into `public`.

### 3.6 Ethics and Responsible Disclosure
Because measurement was strictly passive and collected only public DNS and homepage responses without human participants, personal data, or system probing, it aligns with Menlo Report (Dittrich & Kenneally, 2012) and AoIR 3.0 (franzke et al., 2020) norms. A formal written institutional ethics decision/exemption from UIU has not yet been archived and remains pending prior to peer-reviewed journal submission. To prevent misuse, raw files, institution-level CSVs, and disclosure lists are withheld (`git`-ignored), and results are reported solely in aggregate. Private disclosure packets covering all primary and secondary-domain spoofable government bodies (`13` ministries/agencies: `11` primary, `2` secondary-domain) and financial institutions (`26` banks/MFS: `24` primary, `2` secondary-domain, spanning `24` domestic and `2` foreign institutions) were generated via `measure/make_disclosure_packet.py` and are scheduled for private transmission via BGD e-GOV CIRT and Bangladesh Bank following completion of Round 2, with a planned $\ge 60$-day remediation period prior to peer-reviewed journal submission.

---

## 4. Results

### 4.1 Sample and Measurement Completeness
Round 1 measured `N = 322` Bangladeshi institutions (`313` domestic; `9` foreign banks analysed separately) alongside `104` regional benchmark institutions (`26` each in India, Pakistan, Sri Lanka, and Nepal). Among the `313` domestic institutions, DMARC resolver agreement between `1.1.1.1` and `8.8.8.8` was **100.0%** (`313/313`), and legacy TLS testability was **100.0%** (`313/313`). Five sites (`1.6%`) were unreachable over HTTPS (`308/313` measurable), `8` domains (`2.6%`) lacked an `MX` record (`305/313` mail-capable), and `26` domains (`8.3%`) lacked a single SPF record with a valid lookup count. Team Cymru IP-to-ASN lookups resolved for `207/313` (`66.1%`) domestic domains (`106` unknown ASN, largely due to DNS lookup timeouts); we account for this missingness explicitly in RQ2 sensitivity models (Section 4.3). Live 30-domain quality control (`qc_30_domains.py`, 16 December 2026) confirmed `29/30` (`96.7%`) agreement on both spoofability and valid-certificate HTTPS reachability.

### 4.2 Prevalence Across Bangladeshi Sectors (RQ1 & RQ5)
Across all `313` domestic institutions, **162/313 (`51.8%`, 95% CI `46.2%–57.2%`)** were spoofable under the primary criterion. Spoofability rose to **73.2%** (`229/313`, 95% CI `68.0%–77.8%`) under the strict `p=reject`-only criterion, fell to **47.9%** (`150/313`, 95% CI `42.4%–53.4%`) under the lenient criterion, and reached **53.4%** (`167/313`, 95% CI `47.8%–58.8%`) when considering any associated institutional domain (`52.4%` for website domains alone). Separately, `2/9` (`22.2%`, 95% CI `6.3%–54.7%`) foreign banks were spoofable.

Table 1 summarises spoofability, web-transport controls, and composite posture scores by sector (visualised in **Figure 1**, **Figure 2**, **Figure 3**, and **Figure 4**).

**Table 1. Primary and sensitivity spoofability, core transport indicators, and posture scores by domestic sector (Round 1, $n = 313$).**

| Sector | $n$ | Spoofable (95% CI) | Strict | Lenient | No DMARC | Valid `p=none` | Valid `p=reject` (full) | HTTPS Valid Cert* | Legacy TLS* | DNSSEC Valid | Email Score (0–10) Mean ± SD | Web Score (0–6) Mean ± SD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `FIN-BANK` | 52 | 17/52 (32.7%; 21.5–46.2%) | 75.0% | 21.2% | 11.5% | 13.5% | 25.0% | 44/52 (84.6%) | 15.4% | 5.8% | 7.19 ± 1.99 | 4.00 ± 1.47 |
| `FIN-MFS` | 11 | 5/11 (45.5%; 21.3–72.0%) | 63.6% | 36.4% | 18.2% | 27.3% | 36.4% | 11/11 (100.0%) | 9.1% | 27.3% | 7.00 ± 2.37 | 3.73 ± 1.42 |
| `GOV-MIN` | 58 | 7/58 (12.1%; 6.0–22.9%) | 46.6% | 12.1% | 5.2% | 5.2% | 53.4% | 57/58 (98.3%) | 0.0% | 0.0% | 7.67 ± 1.72 | 5.95 ± 0.29 |
| `GOV-AGY` | 30 | 4/30 (13.3%; 5.3–29.7%) | 53.3% | 13.3% | 10.0% | 3.3% | 46.7% | 14/29 (48.3%) | 20.0% | 6.7% | 7.03 ± 2.20 | 4.43 ± 1.36 |
| `EDU-PUB` | 49 | 38/49 (77.6%; 64.1–87.0%) | 83.7% | 75.5% | 44.9% | 28.6% | 16.3% | 44/47 (93.6%) | 16.3% | 4.1% | 5.51 ± 2.04 | 3.00 ± 1.22 |
| `EDU-PRV` | 113 | 91/113 (80.5%; 72.3–86.8%) | 87.6% | 77.0% | 49.6% | 28.3% | 12.4% | 109/111 (98.2%) | 37.2% | 1.8% | 4.81 ± 2.53 | 3.08 ± 1.41 |
| **All domestic** | **313** | **162/313 (51.8%; 46.2–57.2%)** | **73.2%** | **47.9%** | **29.4%** | **19.2%** | **26.8%** | **279/308 (90.6%)** | **20.8%** | **3.8%** | **6.14 ± 2.47** | **3.94 ± 1.62** |

*Note: Asterisk (\*) indicates HTTPS valid cert denominator excludes 5 unreachable domains ($n = 308$ measurable); `1` `GOV-AGY`, `2` `EDU-PUB`, and `2` `EDU-PRV` sites were unreachable. Full DMARC breakdown also includes `4` duplicate DMARC records (`1.3%`, all in universities), `1` syntactically invalid record (`0.3%`, missing semicolon), and `5` `p=quarantine` records with `pct < 100` (`4` banks, `1` ministry).*

Sector differences were large and statistically significant across all outcomes:
- **Primary spoofable across 6 sectors:** $\chi^2 = 112.60$, $p < 0.0001$, Cramér's $V = 0.600$ (across 3 sector groups: $\chi^2 = 111.87$, $p < 0.0001$, $V = 0.598$).
- **Pairwise sector-group comparisons (Holm-adjusted Fisher tests):** Education (`79.6%`, 129/162) was far more spoofable than both finance (`34.9%`, 22/63; RD = `+44.7%`, 95% CI `+30.6%` to `+56.6%`, OR = `7.29`, $p_{\text{adj}} < 0.0001$) and government (`12.5%`, 11/88; RD = `+67.1%`, OR = `27.36`, $p_{\text{adj}} < 0.0001$). Finance was also significantly more spoofable than government (RD = `+22.4%`, OR = `3.76`, $p_{\text{adj}} = 0.0013$). **H1 is strongly supported** (finance vs. education OR = `0.14`, 95% CI `0.07–0.27`, $p < 0.0001$).
- **Ownership within sector (H3):** Private vs. public differences were not statistically significant in either education (`80.5%` [91/113] vs. `77.6%` [38/49]; RD = `+3.0%`, OR = `1.20`, Fisher $p = 0.6751$) or finance (`36.5%` [19/52] vs. `27.3%` [3/11]; RD = `+9.3%`, OR = `1.54`, Fisher $p = 0.7329$). **H3 is not supported.**
- **Composite scores and secondary transport controls:** Kruskal–Wallis tests confirmed large sector-group variation in both email posture score ($H = 78.44$, $p < 0.0001$, $\varepsilon^2 = 0.247$) and web posture score ($H = 117.45$, $p < 0.0001$, $\varepsilon^2 = 0.372$). Ministries scored highest on web transport (mean `5.95 ± 0.29`, `100%` HSTS, `100%` XCTO, `0%` legacy TLS), whereas national agencies had only `48.3%` valid HTTPS certificates among reachable sites (`14/29`) and `20.0%` legacy TLS, and private universities exhibited `37.2%` legacy TLS acceptance (`42/113`). Overall, `23/313` (`7.3%`) domestic institutions used free webmail in official contact details (`11` private universities, `10` public universities, `1` ministry, and `1` national agency; `0` in domestic banks or MFS). Advanced mail/DNS controls remained scarce across all sectors: DNSSEC validation was `3.8%` overall (`12/313`), MTA-STS `2.2%`, TLS-RPT `3.2%`, and CAA `1.9%`.

**DMARC Report Destinations (RQ5):** Just over half of domestic institutions (`169/313`, `54.0%`, 95% CI `48.5%–59.4%`) published a DMARC `rua` or `ruf` reporting URI. Among reporting-enabled domains (**Table 2**), **47.9%** (`81/169`, 95% CI `40.5%–55.4%`) sent reports outside Bangladesh—highest in government (`69.6%`, 55/79), followed by education (`37.5%`, 15/40) and finance (`22.0%`, 11/50). By destination jurisdiction, `74.0%` (`125/169`) included their own domain, `26.0%` (`44/169`) sent reports to the UK, `14.2%` (`24/169`) to the US, `8.3%` (`14/169`) to generic TLD addresses, and `7.7%` (`13/169`) to external `.bd` domains.

**Table 2. DMARC `rua`/`ruf` report destinations across reporting-enabled domestic domains ($n = 169$).**

| Dimension | Category | Reporting Domains | Share (95% CI) |
|---|---|---|---|
| **By sector group** *(outside Bangladesh)* | Education | 15/40 | 37.5% (24.2%–53.0%) |
| | Finance | 11/50 | 22.0% (12.8%–35.2%) |
| | Government | 55/79 | 69.6% (58.8%–78.7%) |
| | **All reporting domains** | **81/169** | **47.9% (40.5%–55.4%)** |
| **By destination jurisdiction** *(non-exclusive)* | Own domain | 125/169 | 74.0% |
| | United Kingdom (`UK`) | 44/169 | 26.0% |
| | United States (`US`) | 24/169 | 14.2% |
| | Generic TLD (country unattributed) | 14/169 | 8.3% |
| | External `.bd` domain | 13/169 | 7.7% |

### 4.3 Multivariable Predictors and Model Diagnostics (RQ2)
Table 3 presents the main Firth penalised logistic regression (`n = 313`, `162` spoofable events, EPV = `13.73`, **Figure 5**). In the reduced model, `GVIF^(1/(2·df))` was at most `1.55` across all factors (`5.32` max dummy VIF reflecting overlap between `government` and `bd_provider_or_govt`). Model fit and calibration were strong: omnibus $\chi^2(11) = 136.74$, $p < 0.0001$, McFadden $R^2 = 0.315$, Nagelkerke $R^2 = 0.472$, AUC = `0.847` (95% bootstrap CI `0.803–0.892`), Brier score = `0.153`, and Hosmer–Lemeshow $\chi^2(8) = 6.55$ ($p = 0.5860$).

**Table 3. Main Firth penalised logistic regression predicting domain spoofability ($n = 313$).**

| Predictor (Reference) | $\beta$ | Adjusted OR | 95% PL-CI | PL-LRT $\chi^2$ | $p$ |
|---|---|---|---|---|---|
| Sector: `finance` (ref: `education`) | -1.868 | **0.15** | 0.08–0.30 | 31.06 | <0.0001 |
| Sector: `government` (ref: `education`) | -1.612 | **0.20** | 0.05–0.69 | 6.50 | 0.0108 |
| Ownership: `mixed/other` (ref: `public`) | -0.848 | 0.43 | 0.00–6.91 | 0.30 | 0.5842 |
| Ownership: `private` (ref: `public`) | 0.343 | 1.41 | 0.66–3.02 | 0.79 | 0.3741 |
| Mail: `bd_provider_or_govt` (ref: `self_hosted`) | -1.688 | **0.18** | 0.04–0.86 | 4.65 | 0.0311 |
| Mail: `large_managed` (ref: `self_hosted`) | 0.368 | 1.45 | 0.67–3.04 | 0.92 | 0.3383 |
| Mail: `no_mail` (ref: `self_hosted`) | 1.259 | 3.52 | 0.68–23.50 | 2.24 | 0.1348 |
| Mail: `other_foreign` (ref: `self_hosted`) | 0.138 | 1.15 | 0.36–3.62 | 0.06 | 0.8136 |
| Hosting: `cdn_or_global_cloud` (ref: `bd_network`) | -0.610 | 0.54 | 0.22–1.33 | 1.77 | 0.1830 |
| Hosting: `foreign_network` (ref: `bd_network`) | -0.167 | 0.85 | 0.31–2.36 | 0.10 | 0.7464 |
| Hosting: `unknown` (ref: `bd_network`) | -0.122 | 0.89 | 0.41–1.89 | 0.10 | 0.7532 |

Key multivariable findings:
1. **Sector remains the dominant predictor:** Controlling for ownership, mail provider, and hosting, finance (`aOR = 0.15`, $p < 0.0001$) and government (`aOR = 0.20`, $p = 0.0108$) remained far less likely to be spoofable than education.
2. **Managed email does not guarantee DMARC enforcement (H2):** Domains using Google or Microsoft (`large_managed`, `n = 162`) were unadjusted `71.6%` spoofable versus `51.0%` for `self_hosted` (`n = 51`), and showed no protective advantage in the adjusted model (`aOR = 1.45`, 95% PL-CI `0.67–3.04`, $p = 0.3383$). By contrast, `bd_provider_or_govt` (centralised government mail) had substantially lower odds of spoofability (`aOR = 0.18`, $p = 0.0311$; `6.9%` spoofable overall). **H2 is not supported.**
3. **Secondary posture-score models:** In HC3 OLS regression on `email_score` ($R^2 = 0.315$, Adj. $R^2 = 0.290$, $F = 15.63$, $p < 0.0001$), finance scored `2.19` points higher than education ($p < 0.0001$), and `no_mail` domains scored `4.38` points lower ($p = 0.0021$). The pre-registered ordinal logistic regression on `email_score` corroborated both finance (`cOR = 7.28`, $p < 0.0001$) and government (`cOR = 4.18`, $p = 0.0065$) advantages. On `web_score` ($R^2 = 0.439$), government (`+1.75` points, $p < 0.0001$), finance (`+1.00`, $p < 0.0001$), and foreign-network hosting (`+1.00`, $p = 0.0019$) scored significantly higher.
4. **Sensitivity analyses:** Results were stable across all seven sensitivity specifications (`regression.md`): full model with `domain_type` (`AUC = 0.847`), lenient definition (`AUC = 0.839`, finance `aOR = 0.10`, govt `aOR = 0.18`), any-domain (`AUC = 0.845`), `has_mx`-only (`AUC = 0.848`), omitting `hosting` (`AUC = 0.834`, finance `aOR = 0.15`, govt `aOR = 0.18`), complete-case `hosting` (`n = 207`, `AUC = 0.884`, finance `aOR = 0.11`, govt `aOR = 0.05`), and merging `mixed` ($n = 2$) into `public` (`AUC = 0.845`). Under the strict `p=reject`-only outcome (`AUC = 0.746`), sector differences attenuated (`finance aOR = 0.46`, $p = 0.0514$; `govt aOR = 0.86`, $p = 0.8227$) because many banks and government agencies enforce `p=quarantine` rather than `p=reject`.

### 4.4 Regional Benchmark (RQ3 & H4)
Across matched samples of `26` flagship institutions per country (**Table 4**, **Figure 6**), Bangladesh's overall spoofable rate (`26.9%`, 7/26; 95% CI `13.7%–46.1%`) was similar to India (`23.1%`, 6/26; $p_{\text{adj}} = 1.00$) and Pakistan (`30.8%`, 8/26; $p_{\text{adj}} = 1.00$), and lower than Nepal (`50.0%`, 13/26; RD = `-23.1%`, $p_{\text{adj}} = 0.4601$) and Sri Lanka (`53.8%`, 14/26; RD = `-26.9%`, $p_{\text{adj}} = 0.3555$), though small matched sample sizes ($n = 26$) limit statistical power.

**Table 4. Matched South Asian benchmark ($n = 26$ per country; $N = 130$).**

| Country | Overall Spoofable (95% CI) | Finance (Central Bank + Top 10) | Government (5 Ministries) | Education (Top 10 Univs) | Fisher $p_{\text{adj}}$ vs BD |
|---|---|---|---|---|---|
| **BD** | **7/26 (26.9%; 13.7–46.1%)** | **1/11 (9.1%)** | **1/5 (20.0%)** | **5/10 (50.0%)** | Reference |
| **IN** | 6/26 (23.1%; 11.0–42.1%) | 1/11 (9.1%) | 1/5 (20.0%) | 4/10 (40.0%) | 1.0000 |
| **PK** | 8/26 (30.8%; 16.5–50.0%) | 1/11 (9.1%) | 2/5 (40.0%) | 5/10 (50.0%) | 1.0000 |
| **NP** | 13/26 (50.0%; 32.1–67.9%) | 3/11 (27.3%) | 1/5 (20.0%) | 9/10 (90.0%) | 0.4601 |
| **LK** | 14/26 (53.8%; 35.5–71.2%) | 3/11 (27.3%) | 2/5 (40.0%) | 9/10 (90.0%) | 0.3555 |

For **H4**, Bangladesh's matched financial group (central bank plus 10 largest commercial banks) had **9.1%** (`1/11`) spoofable domains—matching India and Pakistan (`9.1%`) and half the regional median excluding Bangladesh (`18.2%`). Thus, **H4 is supported** (performing at least as well as, and numerically better than, the regional median).

### 4.5 Longitudinal Stability (Round 1 vs Round 2)
The pre-registered Round 2 repeat measurement (`25 December 2026`, `22` days after Round 1 on `3 December 2026`) re-measured all `322` Bangladeshi institutions (`313` domestic matched; `9` foreign banks analysed separately). Primary spoofability exhibited **complete temporal stability**: **100.0%** agreement (`313/313`, Cohen's $\kappa = 1.000$, 95% CI `1.000–1.000`, `0` spoofable→protected, `0` protected→spoofable, McNemar exact $p = 1.0000$), with identical stability for any-domain spoofability (`100.0%`, $\kappa = 1.000$) and among foreign banks (`2/9` in both rounds). Strict (`p=reject` only) and lenient (`p=none` + SPF `-all`) definitions each showed `99.7%` agreement ($\kappa = 0.992$ and `0.994`, respectively; `1` protected→spoofable transition each, McNemar exact $p = 1.0000$). **Table 5** summarises stability across outcomes and individual DNS/web indicators.

**Table 5. Longitudinal stability between Round 1 (`3 December 2026`) and Round 2 (`25 December 2026`, matched domestic $n = 313$).**

| Indicator / Outcome | Agreement / Unchanged | Cohen's $\kappa$ (95% CI) or Changed ($n$) | Transitions (S→P / P→S) | McNemar Exact $p$ |
|---|---|---|---|---|
| **Spoofable (primary)** | **313/313 (100.0%)** | **1.000 (1.000–1.000)** | 0 / 0 | 1.0000 |
| Spoofable (strict, `p=reject` only) | 312/313 (99.7%) | 0.992 (0.976–1.000) | 0 / 1 | 1.0000 |
| Spoofable (lenient, `p=none` + `-all`) | 312/313 (99.7%) | 0.994 (0.981–1.000) | 0 / 1 | 1.0000 |
| Any institutional domain spoofable | 313/313 (100.0%) | 1.000 (1.000–1.000) | 0 / 0 | 1.0000 |
| DMARC valid | 312/313 (99.7%) | 1 changed | – | – |
| DMARC policy tag (`p=`) | 311/313 (99.4%) | 2 changed | – | – |
| SPF `all` qualifier | 309/313 (98.7%) | 4 changed | – | – |
| DKIM found (30 selectors) | 311/313 (99.4%) | 2 changed | – | – |
| DNSSEC valid | 312/313 (99.7%) | 1 changed | – | – |
| HTTPS ok | 304/313 (97.1%) | 9 changed | – | – |
| Valid TLS certificate | 305/313 (97.4%) | 8 changed | – | – |
| Accepts legacy TLS (1.0/1.1) | 306/313 (97.8%) | 7 changed | – | – |
| HSTS header | 305/313 (97.4%) | 8 changed | – | – |

Across every individual sector (`FIN-BANK` $n=52$, `FIN-MFS` $n=11$, `GOV-MIN` $n=58$, `GOV-AGY` $n=30$, `EDU-PUB` $n=49$, `EDU-PRV` $n=113$), zero domains transitioned from spoofable to protected (or vice versa) between Round 1 and Round 2, confirming that our baseline estimates are not artefacts of transient DNS failures or single-day measurement noise. Slight turnover in web indicators (`7–9` domains, `2.2%–2.9%`) reflects ordinary website reachability and certificate-renewal churn.

---

## 5. Discussion

### 5.1 Principal Findings and the "Managed Mail Paradox"
Our census reveals a bifurcated—and temporally static—security posture across Bangladesh's institutional internet. Central government ministries (`12.1%` spoofable; web score `5.95/6`) and flagship commercial banks (`9.1%` spoofable among the top 11) perform comparably to regional leaders such as India. However, **51.8%** of all domestic institutions—including **32.7%** of all scheduled banks, **45.5%** of MFS/payment providers, and **79.6%** of universities—remain spoofable, with **zero spontaneous remediation** observed across all `313` domestic institutions over the `22`-day interval between Round 1 and Round 2 ($\kappa = 1.000$).

Crucially, migrating email to Google Workspace or Microsoft 365 (`large_managed`) did **not** protect institutions from spoofing: `71.6%` of managed-mail domains were spoofable versus `51.0%` of self-hosted domains (`aOR = 1.45`, $p = 0.3383$). While managed providers simplify SPF and DKIM configuration (evidenced by `94%` DKIM detection at public universities and `81%` at private universities), DMARC enforcement requires an explicit DNS policy decision by the institution (`p=quarantine` or `p=reject`). Without it, attackers can still spoof an institutional domain even when SPF and DKIM are configured. Conversely, centralised government mail administration via `.gov.bd` infrastructure (`bd_provider_or_govt`, `6.9%` spoofable) demonstrates that standardised DNS templates can rapidly eliminate spoofing exposure at scale.

### 5.2 Regulatory Implications and Cross-Border DMARC Reporting
Half of all reporting-enabled domains (`47.9%`, `81/169`) route DMARC `rua`/`ruf` telemetry outside Bangladesh—primarily to UK (`26.0%`) and US (`14.2%`) processors, including `69.6%` of reporting government institutions. Consistent with Cesar et al. (2026), this highlights a cross-border telemetry dependency: while aggregate `rua` reports contain metadata rather than message bodies, forensic `ruf` reports can contain message headers and snippets. For financial institutions, Bangladesh Bank's *Guideline on ICT Security for Banks and Non-Bank Financial Institutions (Version 4.0)* explicitly mandates that regulated organisations *"implement Sender Policy Framework (SPF), Domain Keys Identified Mail (DKIM), and Domain-based Message Authentication, Reporting, and Conformance (DMARC) for E-mail security"* (Bangladesh Bank, 2023a), while Bangladesh Bank's *Guidelines on Cloud Computing (Version 1.0, BRPD Circular No. 05)* restrict cross-border hosting or processing of customer and sensitive financial data in public or hybrid clouds without prior Bangladesh Bank approval (Bangladesh Bank, 2023b). The `32.7%` spoofability rate among scheduled banks, `45.5%` among MFS providers, and `22.0%` cross-border DMARC reporting rate in finance point to an actionable compliance gap.

### 5.3 Limitations
1. **Passive DKIM lower bound:** Checking 30 common selectors cannot enumerate custom selectors; true DKIM adoption may be higher than detected.
2. **ASN missingness:** Team Cymru IP-to-ASN DNS queries returned empty answers for `33.9%` (`106/313`) of domestic domains during Round 1. Sensitivity models omitting `hosting` (`n = 313`) and restricting to complete ASN cases (`n = 207`) produced identical substantive conclusions (`finance aOR = 0.15 / 0.11`, `government aOR = 0.18 / 0.05`).
3. **Scope and longitudinal follow-up:** Although Round 2 (`25 December 2026`, `22` days post-Round 1) confirmed complete stability of primary spoofability ($\kappa = 1.000$), longer-term post-disclosure remediation remains to be measured after private notices are transmitted. Furthermore, six additional sectors originally envisioned (insurers, NBFIs, hospitals, telecoms, media, e-commerce) were excluded prior to registration to ensure census completeness in the three core sectors, exploratory RQ4 (news-reported fraud cross-tabulation) was deferred to Paper 2 pending completion of news-corpus coding, and frame verification relied on single-researcher audit against regulator lists rather than an independent second reviewer.
4. **Statistical power on small sub-sectors:** MFS providers ($n = 11$) and matched country sub-groups ($n = 5$–$11$) have wide confidence intervals and are interpreted conservatively.

---

## 6. Conclusion

Over half (`51.8%`) of Bangladesh's core banks, payment providers, government bodies, and universities can currently be impersonated via exact-domain email spoofing—with zero spontaneous improvement over a `22`-day repeat measurement ($\kappa = 1.000$)—driven overwhelmingly by missing or monitor-only (`p=none`) DMARC policies in higher education (`79.6%`) and incomplete adoption in financial services (`34.9%`). Because basic email infrastructure (SPF and managed mail) is already widely deployed, enforcing `p=quarantine` or `p=reject` across existing domains offers an immediate, zero-hardware-cost intervention for regulators, BGD e-GOV CIRT, and university IT teams.

---

## Declarations & Availability

- **Funding:** None.
- **Competing interests:** None.
- **Pre-registration:** OSF (`https://osf.io/ma79c`, registered 3 December 2026; deviations logged in `protocol.md` §11).
- **Ethics & Responsible Disclosure:** Strictly passive public measurement with zero human participants or personal data. Formal written institutional ethics approval/exemption from UIU is pending and has not yet been archived. Private disclosure packets prepared in `measure/disclosure/` (`26` banks/MFS and `13` government bodies) are scheduled for private transmission via Bangladesh Bank CSU and BGD e-GOV CIRT following Round 2, with a planned $\ge 60$-day remediation window prior to peer-reviewed journal submission.
- **Data & Code Availability:** Analysis scripts and verified frames are archived at `https://github.com/jeet42-byte/bangladesh-cybercrime-research` (under `study1-email-web-posture/`). Institution-level raw DNS/TLS records and CSV outputs are withheld to avoid publishing actionable vulnerability lists (Protocol §9); aggregate tables and figures are openly available.
- **Author Contributions (CRediT):** Sole author (Ahnaf Akif): Conceptualization, Methodology, Software, Investigation, Data Curation, Formal Analysis, Visualization, Writing – Original Draft, Writing – Review & Editing.

---

## Declaration of generative AI and AI-assisted technologies in the writing process

During the preparation of this work the author used Anthropic's Claude and Google Gemini in order to assist with drafting, structural editing, language refinement, formatting of the manuscript, and development of analysis and document-export scripts (with all figures produced programmatically via `matplotlib` from measured empirical data rather than generative image tools). After using these tools, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article.

---

## References

- Bangladesh Bank. (2023a). *Guideline on ICT Security for Banks and Non-Bank Financial Institutions (Version 4.0)*. Dhaka: Bangladesh Bank. https://www.bb.org.bd
- Bangladesh Bank. (2023b). *Guidelines on Cloud Computing (Version 1.0, BRPD Circular No. 05, 16 March 2023)*. Dhaka: Bangladesh Bank. https://www.bb.org.bd
- Bangladesh Bank. (2026). *Mobile Financial Services (MFS) comparative summary statement*. Dhaka: Bangladesh Bank Payment Systems Department. https://www.bb.org.bd
- Bangladesh Telecommunication Regulatory Commission (BTRC). (2026). *Internet subscribers in Bangladesh (September 2026)*. Dhaka: BTRC. https://www.btrc.gov.bd
- Cesar, G. L., Holz, R., & Jonker, M. (2026). Longitudinal analysis of DMARC across country code Top-Level Domains. *IEEE/IFIP Network Operations and Management Symposium (NOMS 2026)*.
- Dittrich, D., & Kenneally, E. (2012). *The Menlo Report: Ethical principles guiding information and communication technology research*. U.S. Department of Homeland Security, Science and Technology Directorate.
- Dolon, R. H., Ridowan, M., & Mouri, I. J. (2024). The resilience of Digital Bangladesh: A case study on web vulnerabilities in the private sector of Bangladesh. In *Proceedings of the 3rd International Conference on Computing Advancements (ICCA '24)*. ACM. doi:10.1145/3723178.3723203.
- Fox, J., & Monette, G. (1992). Generalized collinearity diagnostics. *Journal of the American Statistical Association*, 87(417), 178–183.
- franzke, a. s., Bechmann, A., Zimmer, M., Ess, C., & Association of Internet Researchers. (2020). *Internet Research: Ethical Guidelines 3.0*. Association of Internet Researchers. https://aoir.org/reports/ethics3.pdf
- Heinze, G., & Schemper, M. (2002). A solution to the problem of separation in logistic regression. *Statistics in Medicine*, 21(16), 2409–2419.
- Janny, S. H. K., Noor, M. A., Sahan, M. E. A. H., Sadnan, S. N., Rahman, M. T., & Bakibillah, A. S. M. (2025). Cyber security threats and web vulnerability analysis of higher educational institutions in Bangladesh. *Bulletin of Electrical Engineering and Informatics*, 14(6), 4651–4664. doi:10.11591/eei.v14i6.9349.
- Karopoulos, G., Kouliaridis, V., & Sanchez, I. (2022, 2023). *Email communication security standards uptake* (EU Joint Research Centre Technical Reports JRC128819 & JRC133313). European Commission.
- Khalil, R. A., & Alamori, B. (2026). Email authentication posture of Iraqi higher education: A passive DNS census of university and college domains. *Research Square*. doi:10.21203/rs.3.rs-11563211/v1.
- Maroofi, S., Korczyński, M., Hölzel, A., & Duda, A. (2021). Adoption of email anti-spoofing schemes: A large scale analysis. *IEEE Transactions on Network and Service Management*, 18(3), 3184–3196. doi:10.1109/TNSM.2021.3065422.
- Masum, M. A., Sachcha, M. R. I., & Nayem, A. (2022). Security analysis of government & financial websites of Bangladesh. *International Journal of Education and Management Engineering*, 12(2), 21–29. doi:10.5815/ijeme.2022.02.03.
- Moniruzzaman, M., Chowdhury, F., & Ferdous, M. S. (2019). Measuring vulnerabilities of Bangladeshi websites. In *2019 International Conference on Electrical, Computer and Communication Engineering (ECCE)*. IEEE. doi:10.1109/ECACE.2019.8679426.
- Rifat, M. A. K., Sultana, Y., & Hossain, B. M. M. (2023). Vulnerabilities assessment of financial and government websites: A developing country perspective. *International Journal of Information Engineering and Electronic Business*, 15(5), 42–53. doi:10.5815/ijieeb.2023.05.05.
- Waheed, L., & Alazab, M. (2026). Measuring baseline web security posture: Tier-1 HTTP security header adoption in the Maldives and the WSHS-B governance metric. *Future Internet*, 18(6), 313. doi:10.3390/fi18060313.

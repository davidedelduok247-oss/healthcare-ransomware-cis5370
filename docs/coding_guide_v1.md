# **Coding Guide v1 – CIS 5370 Healthcare Ransomware Project**

Rules for filling in the shared incident spreadsheet. One row per affected service per incident. Every claim needs a source URL and a supporting quote.

## **1\. Incident ID**

**Definition:** The uuid from the Ransomware Decade dataset, copied exactly as it appears in incidents.csv. Every row for the same incident uses the same ID.

**Example:** An incident with 3 affected services gets 3 rows, all with the same ID.

**Why:** It ties each row back to the dataset so anyone can check the work, which keeps the study reproducible.

## **2\. Organization Name**

**Definition:** The name of the care-delivering organization that was attacked, as written in its own public statement. If a hospital belongs to a larger system, list both, for example "Hospital X (part of Health System Y)".

**Rule:** If the organization actually attacked is a vendor, insurer or pharmaceutical company, the incident is ineligible even if hospitals felt the effects. Flag it so it can be logged in the exclusion log and replaced with the next record.

**Vendors and other excluded types (team decision):** A vendor attack stays in only if the care provider itself confirms ransomware and says its own care was disrupted. TransForm Shared Service Organization passes because it is the shared IT organization owned by its member hospitals, and those hospitals confirmed ransomware. Pharmacies, regulators, biotech companies and organizations that have since closed are also ineligible.

**Why:** The assignment only counts organizations that deliver care, so this column is where eligibility is checked.

## **3\. Ransomware Confirmed? (Yes / No / Unclear) \+ Source**

**Definition:** Whether public sources confirm the incident was ransomware.

* **Yes:** The organization, a regulator or a government agency says "ransomware", or the organization confirms that an unauthorized party encrypted its systems.  
* **Unclear:** Sources only say "cyberattack", "security incident" or "network outage".  
* **No:** A source says it was something else, such as data theft with no encryption.

**Source priority (most to least trusted):**

1. The organization's own statement  
2. Government or regulator records (HHS breach notices, court filings)  
3. Reputable news outlets, useful for finding details but not enough to confirm ransomware  
4. A ransomware group's leak-site claim, which can point to an incident but never confirms ransomware on its own

**Rule:** Only "Yes" incidents stay in the study. "Unclear" and "No" go in the exclusion log and are replaced with the next record.

**Stricter confirmation rule (team decision):** Code Yes only when the organization itself, a regulator or a government agency uses the word "ransomware", or the organization confirms that an unauthorized party encrypted its systems. A ransom demand, a news headline or a leak-site claim is not enough on its own, even when several outlets repeat it. Michael Garron Hospital and Harvard Eye Associates were excluded under it.

**Why:** Verifying ransomware rather than an unspecified cyberattack is the first technical challenge listed in the assignment.

## **4\. Affected Service**

**Definition:** The specific technical system or service a source says went down or was taken offline. One service per row, chosen from this fixed list:

* EHR / medical records  
* Imaging (radiology, PACS)  
* Laboratory  
* Pharmacy  
* Scheduling / patient portal  
* Phones / email / communications  
* Billing  
* Network-wide / "all systems"  
* Other (describe)

**Rule:** If a source only says "systems were down" without naming one, use Network-wide. Do not guess which systems were affected.

**Example:** "The hospital's electronic health record system was taken offline" is coded as EHR / medical records.

**Legacy vs active-care systems:** Note whether a source says the affected system was used for current patient care or was an archive or legacy system kept only for old records. Put that detail and its quote in the notes. An archive outage alone is not evidence that care was disrupted.

**Why:** A fixed list lets the analysis script count and group rows. Free-text labels such as "EHR", "Epic" and "records" would be counted as different services.

## **5\. Operational Effect**

**Definition:** What happened to care delivery as a result of the service failure. This is the operational impact on patients and staff, not the technical one. Choose from:

* Ambulance diversion  
* Appointment / procedure cancellations  
* Delays in care  
* Patient transfers  
* Reduced services  
* Other (describe)

**Test:** Column 4 answers "What broke?" Column 5 answers "What happened to patients and staff because of it?"

**Example:** EHR down (column 4\) led to "ambulances diverted to nearby hospitals" (column 5).

**Rule:** If a source names an outage but says nothing about care, mark this column Not reported. Do not assume an effect.

**Why:** Separating a service failure from its downstream effect on care is the second technical challenge in the assignment, and this rule keeps us from inferring patient harm.

## **6\. Workaround**

**Definition:** What staff did to keep operating while the system was down, as stated by a source.

**Common examples:** Paper charts, manual or handwritten orders, phone or fax instead of digital systems, runners carrying results by hand, routing patients to another facility.

**Example:** "Staff reverted to paper records" is coded as Paper charts.

**Rule:** Only record workarounds a source states. "Downtime procedures were activated" counts and is recorded as written. If no workaround is mentioned, mark Not reported.

**Why:** Workarounds show how hospitals adapted, which supports the security insights in the report.

## **7\. Recovery Milestone (Technical Restoration / Operations Resumed / Ongoing Limitations) \+ Date**

**Definition:** A point in recovery reported by a source, sorted into one of three stages:

* **Technical restoration:** Systems are back online, for example "systems restored" or "EHR back online".  
* **Operations resumed:** Care is back to normal, for example "resumed normal operations", "diversion lifted" or "appointments rescheduled".  
* **Ongoing limitations:** Problems remain, for example "some systems still offline" or "patient portal remains unavailable".

**Date:** Use the date the source gives. If sources conflict, use the organization's own statement and note the conflict. If no date is given, write Not reported.

**Test:** "Are the computers working?" is technical restoration. "Are patients getting normal care?" is operations resumed. They often happen on different dates, and that gap is a finding.

**Example:** "Epic access restored on May 20" is Technical restoration, May 20\. "All services fully resumed June 5" is Operations resumed, June 5\. These are two separate rows.

**Rule:** One milestone per row. If a source only says "recovered" with no detail, pick the closest stage and paste the quote so reviewers can check the call.

**Why:** Defining recovery milestones consistently is the fourth technical challenge in the assignment.

## **8\. Reporting Status (Reported / Not Reported / Reported Absent)**

**Definition:** Applies to columns 5 to 7 (operational effect, workaround, recovery).

* **Reported:** A source describes it.  
* **Not reported:** No source mentions it either way.  
* **Reported absent:** A source explicitly says it did not happen.

**Example:** A source says nothing about ambulances: Not reported. A source says "emergency services remained open, no diversion": Reported absent.

**Why:** The assignment requires coding these separately and warns against treating unreported effects as absent. It also lets us report gaps as findings, for example how many of the 24 incidents had no recovery date.

## **9\. Source URL**

**Definition:** A direct link to the page that supports the claim in that row: the article, press release or notice.

**Rules:**

* Use the specific page, not a homepage.  
* If a page might disappear, also save it on the Wayback Machine (web.archive.org) and paste the archive link.  
* When sources conflict, record both on separate rows and note the conflict.

**Why:** Every claim has to be checkable, and broken links weaken the report's references.

## **10\. Supporting Quote**

**Definition:** The exact sentence from the source that supports the row, copied word for word in quotation marks.

**Rules:**

* Keep it to one or two sentences.  
* Do not paraphrase, so anyone can match it to the page.  
* Rows marked Not reported have no quote. Rows marked Reported absent need the quote that says it did not happen.

**Example:** "The hospital diverted ambulances to nearby facilities while systems were down."

**Why:** This is the evidence trail. It settles disagreements in the cross-check because both coders can look at the same quote.

## **11\. Incident Dates**

**Definition:** The dates an incident is known by. Sources often give different dates for the same attack, so record each kind separately:

* **Attack date:** When the attacker got in or deployed ransomware, if a source reports it.  
* **Discovery date:** When the organization says it detected the incident.  
* **Dataset date:** The incident-date in the Ransomware Decade record.

**Rule:** Use the organization's own statement for the attack and discovery dates. If the dataset date differs, keep the dataset value for selection and note the difference. Dataset dates are sometimes the date of a news story or breach notice, not the attack.

**Example:** Cheyenne Regional Medical Center is dated 2022-03-26 in the dataset, but the Kronos attack behind it happened in December 2021\. SickKids is dated 2022-11-30, but the hospital reports the attack on December 18, 2022\.

**Why:** Resolving conflicting accounts and dates across sources is the third technical challenge in the assignment.

## **12\. Multi-facility Attacks and Duplicates**

**Definition:** One attack that hits several hospitals under the same parent organization or shared service provider.

**Rule:** Code the attack once, as one incident, at the parent level. Keep the uuid and organization name of the first record in hash order, add the parent organization in column 2, and list the affected facilities that sources name. Later records for the same attack go in the exclusion log as duplicates and are replaced with the next record.

**Example:** Virginia Mason Franciscan Health and Immanuel Medical Center were both hit in the October 2022 CommonSpirit Health attack. VMFH comes first in hash order, so it is coded as "Virginia Mason Franciscan Health (part of CommonSpirit Health)" and Immanuel is logged as a duplicate. Waterbury Health is logged the same way as a duplicate of the August 2023 Prospect Medical Holdings attack.

**Why:** Counting one attack several times would overstate its patterns in a sample of 24 incidents.
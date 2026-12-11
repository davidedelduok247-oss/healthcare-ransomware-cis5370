# **Coding Guide (Version 2\) – CIS 5370 Healthcare Ransomware Project**

Rules for filling in the shared incident spreadsheet. Use one row for each affected service and operational effect per incident. Every claim needs a source URL and a supporting quote.

## **1\. Incident ID**

Copy the uuid exactly as it appears in the Ransomware Decade incidents.csv. Every row for the same incident uses the same ID, so an incident with 3 affected services gets 3 rows with one ID.

## **2\. Organization Name**

The care delivering organization that was attacked,  
**Eligibility:** If the organization that is attacked is a vendor, insurer or pharmaceutical company, the incident is ineligible even if hospitals felt the effects of it. Log it in the exclusion log and replace it with the next record. A vendor attack stays in only if the care provider itself confirms ransomware and it says its own care was disrupted.

## **3\. Ransomware Confirmed (Yes / No / Unclear) \+ Source**

> * **Yes:** The organization, a regulator or a government agency uses the word "ransomware", or when the organization confirms that an unauthorized party encrypted its systems. A news outlet only counts when it confirms that the attack happened directly with the organization.  
> * **Unclear:** Sources only say "cyberattack", "security incident" or "network outage".  
> * **No:** A source says it was something else.

Only "Yes" incidents stay in. "Unclear" and "No" go in the exclusion log and they are replaced with the next record. A ransom demand, a news headline or a leak site claim is not enough on its own.  
**Source priority:** (1) the organization's own statement, (2) government or regulator records, (3) reputable news outlets, (4) a ransomware group's leak site claim, which can point to an incident but never confirms it.

## **4\. Affected Service**

The specific system a source says went down or was taken offline, one per row: EHR / medical records; Imaging (radiology, PACS); Laboratory; Pharmacy; Scheduling / patient portal; Phones / email / communications; Billing; Network-wide / "all systems"; Other (describe).  
**Rules:** If a source only says "systems were down", use Network-wide and do not guess which systems were affected. Use Network-wide when the organization shut down its whole network to contain the attack, even if only some systems were encrypted, and when a source describes care effects from the whole outage without naming a system.   
**Legacy systems:** Put in the notes, with its quote, whether the system was used for current care or was an archive that would have been kept for old records. An archive outage alone is not evidence that the care was disrupted.

## **5\. Operational Effect**

What happened to care because of the service failure: Ambulance diversion; Appointment / procedure cancellations; Delays in care; Patient transfers; Reduced services; Other (describe). Column 4 answers "What broke?" and then column 5 answers "What happened to patients and staff because of it?"   
**Rules:** If a source names an outage but says nothing about care, log Not reported and do not assume an effect. Going to paper or manual charting is a workaround, not an effect. Diverting or turning patients away is an effect, not a workaround. If one service has two reported effects, like cancellations and diversion, give each of them their own row.

## **6\. Workaround**

What staff did to keep operating while the system was down. If none is mentioned, mark Not reported.  
**Rules:** Only count a workaround for a service if the source connects it to that service, and list every workaround a source gives for that service. Steps taken to contain the situation, such as shutting down the network, and carrying out forensic investigations are not workarounds nor recovery.

## **7\. Recovery Milestone \+ Date**

> * **Technical restoration:** systems are back online, for example if the source says "systems restored" or "EHR back online".  
> * **Operations resumed:** care is back to normal, if the source says "resumed normal operations", "diversion lifted" or "appointments rescheduled".  
> * **Ongoing limitations:** the problems remain, for example "some systems still offline" or "patient portal remains unavailable".

If computers are working, it is "technical restoration”, and if patients are getting normal care, it is “operations resumed”. They often happen on different dates, and that gap can be logged. **Rules:** One milestone per row. If a source only says "recovered", pick the closest stage and use the quote. Being restored, expected to return or hope to be restored are not finished milestones, so make sure to code them as “Ongoing limitations”. If possible be sure to check for a later source before you code recovery, and also make sure to use the latest milestone you can find.  
**Date:** Use the date the source gives. If no date is given, write “Not reported”. If the only date is when the recovery was reported, not when it happened, use it but make sure to write that in the notes.

## **8\. Reporting Status (Reported / Not reported / Reported absent)**

Applies to the effect, workaround and recovery columns. **Reported:** a source describes it. **Not reported:** no source mentions it either way. **Reported absent:** a source explicitly says it did not happen.

## **9\. Source URL**

A direct link to the article, press release or notice supporting the row, not a homepage. If sources conflict, record both on separate rows and note down the conflict. 

## **10\. Supporting Quote**

The exact sentence from the source, quoted, one or two sentences long. Do not paraphrase. Rows marked Not reported have no quote, rows marked Reported absent need the quote that says that incident did not happen.

## **11\. Incident Dates**

Record each date separately: the **attack date**, the **discovery date,** and the **dataset date**. Use the organization's statement for attack and discovery dates. If the dataset date is different, keep it for selection and make sure to note the difference, since that date might be the date of a news story or even notice of the breach.

## **12\. Multi-facility Attacks and Duplicates**

When one attack affects multiple hospitals in the same parent organization or shared service provider, code it at the parent level. Keep the uuid and the name of the first record, and then add the parent organization in column 2, and list the facilities sources name. If you come across  later records in the same attack. Log them in the exclusion log as a duplicate.

## **Changes from version 1**

Made after the cross-check of 6 incidents.

> * One row per service and effect (Memorial).  
> * Paper is a workaround, and diverting patients is an effect (Sky Lakes, Dickinson, Memorial).  
> * A workaround will only count for the service the source ties it to, and all are listed (Sky Lakes, Memorial).  
> * Whole outage effects and a full network shutdown goes down as “Network wide” (Sky Lakes, Suncoast).  
> * Services staying open are Reported absent (Dickinson).  
> * Check later sources for recovery, and "being restored" is counted as “Ongoing limitations”. (Dickinson, VMFH).  
> * A news outlet that confirmed the attack directly with the organization is eligible (Valley Health, Jordan).
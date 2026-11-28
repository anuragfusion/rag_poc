import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make

WAVE = "08"
LOB = "Professional Liability"
R = []
add = R.append

# ---------------- c0175 ----------------
add(make(
    "What is the difference between Professional Liability and Errors & Omissions insurance?",
    "The terms are often used interchangeably, but there are some differences. Professional Liability "
    "insurance is designed to protect professionals such as doctors, lawyers, architects, engineers and "
    "other service providers from claims of negligence, errors, omissions or malpractice in the course of "
    "their professional duties, and it covers a broad range of professional services. Errors and Omissions "
    "(E&O) is a specific type of professional liability insurance primarily associated with professionals "
    "who provide advice, expertise or consulting services, covering claims arising from errors, omissions "
    "or negligent acts related to that advice or service.",
    ["c0175"], LOB, "compare"))

add(make(
    "Which kinds of businesses typically buy E&O coverage?",
    "E&O insurance is commonly purchased by professionals who provide advice, expertise or consulting "
    "services. The training names insurance agents, real estate agents, financial advisors, consultants "
    "and technology service providers as typical buyers, because their exposure comes from errors, "
    "omissions or negligent acts related to the professional advice or services they provide.",
    ["c0175"], LOB, "definition"))

add(make(
    "What is Professional Liability insurance meant to respond to?",
    "It responds to claimed harm or financial loss caused by the professional's alleged failure to perform "
    "or deliver services to the expected standard of care. That covers claims of negligence, errors, "
    "omissions or malpractice arising in the course of the insured's professional duties.",
    ["c0175"], LOB, "definition"))

# ---------------- c0176 ----------------
add(make(
    "A surgeon is sued for malpractice after a negligent error during an operation. What does his Professional Liability policy do?",
    "The surgeon's Professional Liability insurance comes into play. It covers the legal costs of defending "
    "the lawsuit, as well as any potential settlement or judgment if the surgeon is found liable for the "
    "patient's injuries. In the training example the patient suffered serious complications requiring "
    "additional medical treatment and filed suit alleging medical malpractice.",
    ["c0176"], LOB, "scenario"))

add(make(
    "Our client is a law firm. A client lost a contract case because the attorney misread a clause. Is that covered?",
    "Yes, that falls under Professional Liability. A lawyer's alleged failure to properly research and "
    "interpret certain clauses in a contract, leading the client to lose the case in court, is legal "
    "malpractice, which is a form of professional negligence. The lawyer's Professional Liability policy "
    "would cover the legal expenses of defending the lawsuit and any damages awarded to the client if the "
    "lawyer is found liable for the errors in providing legal advice.",
    ["c0176"], LOB, "scenario"))

# ---------------- c0177 ----------------
add(make(
    "A real estate agent gave a buyer wrong zoning information and the buyer lost money. Which policy responds?",
    "The agent's E&O policy responds. In the training example the agent unknowingly provided inaccurate "
    "information about the property's zoning, and the client later discovered certain desired developments "
    "were not allowed. The client suffered financial losses and filed a claim for errors and omissions in "
    "providing accurate information, and the E&O policy covers the costs of defending the claim and any "
    "damages awarded, up to the policy limits.",
    ["c0177"], LOB, "scenario"))

add(make(
    "An IT consultant botched a software implementation and the client lost critical data. How does E&O respond?",
    "The consultant's E&O insurance comes into play. Because a mistake in the implementation process "
    "destroyed critical data and caused significant business disruption and financial loss, the client sued "
    "alleging errors and omissions. E&O covers the legal defense costs and any damages awarded to the client "
    "if the consultant is found liable for the errors in implementing the software system.",
    ["c0177"], LOB, "scenario"))

add(make(
    "What sections make up a Professional Liability / E&O policy?",
    "Professional Liability and E&O policies have a similar structure to other policies. They contain the "
    "Declarations, the Schedule List of forms, the Insuring Agreement, which itself contains the Conditions, "
    "Definitions and Exclusions, and the Endorsements.",
    ["c0177", "c0178"], LOB, "form"))

# ---------------- c0178 ----------------
add(make(
    "Why doesn't my Professional Liability policy have a Schedule of Classifications?",
    "That is the one section commonly missing from Professional Liability / E&O policies, and it is normal. "
    "Not all of these policies have one because the policy is underwritten to cover a specific service or "
    "exposure provided by the client rather than a list of classifications. It is common instead for the "
    "classification to be listed on the Declarations page, which may or may not always include a rating "
    "basis, and each carrier form varies.",
    ["c0178"], LOB, "form"))

add(make(
    "What information is shown on the Declarations page of a Professional Liability policy?",
    "The Declarations section sits at the beginning of the policy and provides information about the carrier, "
    "the insured and the policy coverage details. It typically shows carrier information, the policy number, "
    "insured information such as named insured and mailing address, agent information, the policy term dates, "
    "limits and deductible information, premium, the location schedule, and the retroactive date, which only "
    "applies to claims-made policies. It is commonly multiple pages long and is considered the most "
    "informative and important section of the policy, and in some samples the schedule of endorsement forms "
    "is shown there too.",
    ["c0178"], LOB, "form"))

add(make(
    "What does the Insuring Agreement do in a Professional Liability policy?",
    "The Insuring Agreement identifies the policy form type and outlines the core coverage provided by the "
    "carrier. It is further broken down into sections covering the Conditions of the coverage being provided, "
    "the Exclusions that may apply, and specific Definitions for the various terms used throughout the policy.",
    ["c0178"], LOB, "definition"))

# ---------------- c0179 ----------------
add(make(
    "What are the three Professional Liability policy form types I need to confirm?",
    "A Professional Liability policy can be written on an Occurrence form, a Claims-Made Reported form, or a "
    "Claims-Made Incident Sensitive form. Confirming which one applies matters for marketing purposes, for "
    "advising a client on the quote options available, and for determining how coverage will be triggered in "
    "the event of a claim. The Claims-Made Reported form in particular is very strict on the conditions that "
    "trigger coverage and will deny claims if all conditions are not met.",
    ["c0178", "c0179"], LOB, "compare"))

add(make(
    "How does a Professional Liability policy define a 'Claim'?",
    "A Claim means a written demand for damages or monetary relief. Examples given in the training include a "
    "lawsuit, an attorney lien, a legal notice, or a written letter by a third party demanding compensation.",
    ["c0179"], LOB, "definition"))

add(make(
    "What counts as an 'Incident' or 'Wrongful Act' under these policies?",
    "An Incident or Wrongful Act means any event that occurs, actual or alleged, for breach of duty, "
    "negligent act, error, or personal injury causing financial loss, committed by the insured while "
    "performing their professional services. It is distinct from a Claim, which is the written demand for "
    "damages that may later follow.",
    ["c0179"], LOB, "definition"))

# ---------------- c0180 ----------------
add(make(
    "What is a retroactive date and what does it do on a claims-made policy?",
    "A Retroactive Date is a date shown on the declarations page that identifies when coverage under a "
    "claims-made policy begins. Normally a claims-made policy limits coverage to incidents that occur and "
    "turn into claims reported to the carrier during the same policy term. The retroactive date means the "
    "carrier may still respond for a claim resulting from an incident that occurred prior to the current "
    "policy period, as long as the incident occurred after the retroactive date shown on the declarations page.",
    ["c0179", "c0180"], LOB, "definition"))

add(make(
    "What date should the retroactive date be set to, and what happens at renewal or when we move carriers?",
    "The starting date for retroactive coverage should be the first date the claims-made policy was put in "
    "force for the client. That same date then carries over onto each renewal or rewrite to a new carrier, "
    "until the policy is no longer on a claims-made form or there is no further need for coverage because "
    "the insured is out of business. Carrying it forward protects against gaps in coverage and denied claims, "
    "since most incidents do not develop into a formal claim such as a lawsuit during the same policy year.",
    ["c0180"], LOB, "workflow"))

add(make(
    "Walk me through an example of how a retroactive date determines coverage.",
    "In the training example, a claims-made policy form was purchased back on 10/27/2020, and the current "
    "policy period is 10/27/2022 to 10/27/2023 with a retroactive coverage date of 10/27/2020. That means the "
    "carrier would potentially provide coverage for any incident that has now developed into a claim, as long "
    "as the incident occurred after 10/27/2020.",
    ["c0180"], LOB, "numeric"))

# ---------------- c0181 ----------------
add(make(
    "What does Occurrence form mean on a Professional Liability policy?",
    "An Occurrence form policy is the broadest in coverage and is preferred when possible. It means the policy "
    "covers claims that developed from incidents that occurred during the policy period, regardless of whether "
    "the claims are reported during that policy period or at a later date.",
    ["c0180", "c0181"], LOB, "definition"))

add(make(
    "A medical facility had an Occurrence policy with Hartford, then moved to Chubb. An injury from the Hartford year is being sued on now. Which carrier handles it?",
    "Hartford handles it, because on an Occurrence form the carrier on risk when the incident occurred is the "
    "one that responds. In the training example the facility had an Occurrence form with Hartford from January "
    "1, 2022 to January 1, 2023 and rewrote to Chubb, also Occurrence, effective January 1, 2023. A patient "
    "suffered a pressure ulcer in May of 2022 that became infected and contributed to the patient's death in "
    "December of 2022, and the family filed suit in June of 2023. Since the pressure ulcer occurred in May of "
    "2022 during the Hartford policy term, the claim is filed with Hartford, and it does not matter when the "
    "claim is received or reported.",
    ["c0181"], LOB, "scenario"))

add(make(
    "How common is Occurrence form in Professional Liability, and how would I spot it on the policy?",
    "It is rare for Professional Liability / E&O policies to be written on an Occurrence form, but some "
    "carriers will write it for low hazard risks or small businesses, depending on the services being "
    "provided. If the policy is written on an Occurrence form there will be no indication of a retroactive "
    "date on the Declarations page, and the Insuring Agreement may specify that it is written on an "
    "Occurrence form.",
    ["c0181"], LOB, "form"))

# ---------------- c0182 ----------------
add(make(
    "What triggers coverage under a Claims-Made Reported policy?",
    "Under a Claims-Made Reported (CMR) policy, the incident or Wrongful Act causing the claim must occur "
    "during the policy period or after the retroactive date shown on the Declarations page, and the Claim "
    "must be reported to the insurance company during the policy period in which it was first made known to "
    "the insured. Coverage is only triggered once a formal claim has been made against the insured, such as a "
    "lawsuit or an attorney letter being received, and the insured must then report it to the carrier before "
    "the current policy term expires.",
    ["c0181", "c0182"], LOB, "definition"))

add(make(
    "What happens if my client doesn't report a claim to the carrier before the claims-made policy expires?",
    "The carrier will not respond for coverage. On a claims-made reported policy, if the claim is not "
    "submitted to the insurance carrier prior to the expiration of the policy, coverage is lost even if the "
    "incident causing the claim occurred after the retroactive date on the policy.",
    ["c0182"], LOB, "exclusion"))

add(make(
    "A contractor finished a job in December 2022 and got a faulty workmanship claim in June 2023. He has a claims-made reported policy with a retroactive date of January 1, 2022. Is he covered?",
    "Yes, he is covered. The client noticed a structural issue in the renovated area in June 2023 and filed a "
    "claim for faulty workmanship, and the contractor immediately reported it to his insurance company. "
    "Because the incident occurred after the retroactive date of January 1, 2022 shown on the policy, and the "
    "claim was reported prior to the expiration of his current policy term, the carrier will respond and "
    "provide coverage.",
    ["c0182"], LOB, "scenario"))

# ---------------- c0183 ----------------
add(make(
    "My client sat on a lawsuit until after renewal because he was worried about his premium. What happens?",
    "The carrier will deny the claim. In the training example a consultant had a claims-made reported policy "
    "effective January 1, 2022 to January 1, 2023 with a retroactive date of January 1, 2021. He gave bad "
    "advice in February 2022, suit was filed in October of 2022, and fearing the open claim would raise his "
    "premium so close to renewal he did not report it until January of 2023. The carrier denied the claim "
    "because it was not reported in the same policy year the claim was filed, leaving the consultant "
    "responsible for the legal proceedings and associated costs independently.",
    ["c0183"], LOB, "scenario"))

add(make(
    "What does Claims-Made Incident Sensitive mean?",
    "A Claims-Made Incident Sensitive (CMIS) policy requires only that the Incident or Wrongful Act occur and "
    "be reported to the carrier during the policy period, even if it has not yet developed into a formal "
    "claim. If the incident is reported to the carrier before the policy expiration date and then develops "
    "into a claim during a subsequent policy term, coverage is triggered under the policy where the incident "
    "was first reported, not the policy term when the claim was first reported.",
    ["c0183"], LOB, "definition"))

add(make(
    "Claims-made reported versus claims-made incident sensitive: what's the practical difference?",
    "The difference is what you have to report and when. A Claims-Made Reported policy only triggers once a "
    "formal claim has been made against the insured, and that claim must be reported to the carrier before "
    "the current policy term expires or coverage is denied. A Claims-Made Incident Sensitive policy lets the "
    "insured report the Incident or Wrongful Act itself during the policy period even though it has not yet "
    "become a formal claim, and if it later becomes a claim in a subsequent term, coverage attaches back to "
    "the policy where the incident was first reported.",
    ["c0182", "c0183"], LOB, "compare"))

# ---------------- c0184 ----------------
add(make(
    "Why is Claims-Made Incident Sensitive considered the better claims-made form?",
    "It is the most ideal form for policies that are claims-made because an Incident or Wrongful Act can occur "
    "during a policy period but take much longer to develop into a formal written Claim, and the carrier who "
    "was providing coverage when the incident occurred should be the carrier who responds for coverage. The "
    "incident sensitive form achieves that by attaching coverage to the policy term in which the incident was "
    "reported.",
    ["c0184"], LOB, "compare"))

add(make(
    "On a CMIS policy, what happens if the client never turns in the incident report?",
    "If incident reports are not turned in by the client, the claim is submitted under the policy term in "
    "which the claim is first received. Coverage will be provided under that policy term, assuming the "
    "incident causing the claim occurred after the retroactive date shown on the policy.",
    ["c0184"], LOB, "scenario"))

# ---------------- c0185 ----------------
add(make(
    "A surgical instrument was left in a patient in April 2022, found in October 2022 and reported then, and the attorney letter arrived in May 2023. Which policy term defends the claim?",
    "The 2022-2023 policy term defends it. The facility had a claims-made incident sensitive Professional "
    "Liability policy effective January 1, 2022 to January 1, 2023 with a retroactive date of January 1, 2020, "
    "and it reported the incident to the carrier in October 2022 even though no formal claim existed yet. Even "
    "though the claim is first made in May of 2023, during the 2023-2024 policy term, the earlier incident "
    "report means the claim is defended under the 2022-2023 term. Had the incident not been reported, it would "
    "have been defended under the 2023-2024 term.",
    ["c0184", "c0185"], LOB, "scenario"))

add(make(
    "Why does it matter which policy term a claim gets defended under?",
    "There are a few reasons. First, policy limits are utilized effectively and appropriately according to "
    "when the actual injury first occurred, which prevents unnecessary depletion of coverage in subsequent "
    "policy periods. Second, it helps manage loss runs effectively and gives a more accurate overall picture "
    "of claim events during underwriter review. Third, a claim defended under the appropriate policy term "
    "based on when the incident occurred will likely fall into a prior policy term and therefore drop off the "
    "5-year loss run used for underwriting faster than a claim defended under the term in which it was first "
    "made and reported.",
    ["c0185"], LOB, "workflow"))

add(make(
    "Is a retroactive date always a sign of a claims-made policy?",
    "Checking for a retroactive date is the first test, and a claims-made policy will always include one. "
    "There are certain exceptions where an Occurrence form will pick up a retroactive date if the policy is "
    "being switched from Claims-Made to Occurrence, but the training notes these cases are extremely rare.",
    ["c0185", "c0186"], LOB, "form"))

# ---------------- c0186 ----------------
add(make(
    "How do I tell from the policy wording whether a policy is claims-made reported or claims-made incident sensitive?",
    "Read the Insuring Agreement language and the reporting requirements. Look for specific references to "
    "\"claims-made and reported\" or \"claims-made incident sensitive\" terminology, then find the section "
    "describing the client's duties in reporting claims to the carrier. A claims-made and reported policy "
    "will typically state that coverage is provided for claims that occur and are reported to the carrier "
    "during the policy period, while a claims-made incident sensitive policy allows incidents to be reported "
    "in a prior policy term as long as they fall within the retroactive date.",
    ["c0186"], LOB, "workflow"))

add(make(
    "What are the primary rating factors used to price a Professional Liability policy?",
    "Premium is determined by one of three rating exposures. Sales or revenues is the most common rating "
    "exposure used for the majority of Professional Liability policies. Payroll is less common but can be "
    "used for professional contractors performing a physical professional labor or service. Units is the "
    "least common and is primarily used when rating medical care facilities, where units can represent the "
    "number of professional staff or the number of available patient beds for treatment.",
    ["c0186"], LOB, "definition"))

# ---------------- c0187 ----------------
add(make(
    "What limits do Professional Liability policies typically carry and how are they structured?",
    "Limits vary depending on the needs of the business, which may be driven by contract requirements or "
    "actual exposure, and policy limits can range anywhere from $1,000,000 to $10,000,000 depending on the "
    "carrier. As with most liability coverages you will generally see a limit that applies Per Claim and a "
    "limit that applies Per Policy or Policy Aggregate, for example $2,000,000 Per Claim / $2,000,000 "
    "Aggregate.",
    ["c0187"], LOB, "numeric"))

add(make(
    "Are defense costs inside or outside the limit on a Professional Liability policy?",
    "It depends on the policy. The limits can include defense costs, or the policy could provide defense costs "
    "separately outside of the policy limits, so you need to confirm which applies on the specific form you "
    "are reviewing.",
    ["c0187"], LOB, "definition"))

add(make(
    "What sublimits should I watch for on a Professional Liability policy?",
    "It is typical for Professional Liability policies to include additional sublimits for coverages such as "
    "Crisis Management Expenses or Regulatory Proceedings. These sublimits are usually significantly less than "
    "the Per Claim limit on the policy. Review the policy carefully for all coverage limits and sublimits when "
    "updating your agency management system or preparing applications for marketing purposes.",
    ["c0187"], LOB, "numeric"))

add(make(
    "What deductible range is common on Professional Liability / E&O policies?",
    "It is common for Professional Liability and E&O policies to have deductibles ranging from $5,000 to "
    "$25,000, and that can be higher or lower depending on the industry and the claim history of the account. "
    "Note that some declarations pages use the term Self-Insured Retention instead of Deductible.",
    ["c0187"], LOB, "numeric"))

# ---------------- c0188 ----------------
add(make(
    "What is the difference between a deductible and a self-insured retention on an E&O policy?",
    "Both are mechanisms making the insured responsible for a portion of the payments on each claim, but they "
    "work differently. With a Deductible, the carrier will normally begin defending the claim right away and "
    "then bill the insured separately at a later date to recoup the deductible amount, which prevents delays "
    "in the claim resolution process. With a Self-Insured Retention (SIR), the insured is required to pay all "
    "expenses out of pocket immediately until the SIR amount is satisfied, before the carrier will pay any "
    "expense.",
    ["c0188"], LOB, "compare"))

add(make(
    "Can I add an additional insured to a Professional Liability policy?",
    "It is possible for some Professional Liability / E&O policies to have Blanket or Scheduled Additional "
    "Insured endorsements, but they are not commonly seen the way they are on General Liability policies. The "
    "reason is that the Professional Liability / E&O policy is written to cover a specific exposure for the "
    "client.",
    ["c0188"], LOB, "endorsement"))

add(make(
    "Why do I need to read the exclusion endorsements so carefully on an E&O policy?",
    "Because the endorsements are where you find out what the carrier has carved out of the client's own "
    "operations or services. The training gives the example of a manufacturer producing CBD oil or other hemp "
    "related products, which may carry an endorsement excluding coverage if levels of CBD or other chemicals "
    "included go beyond a certain percentage. Read through the exclusion endorsements in particular to make "
    "sure they are not excluding coverage related to your client's operations.",
    ["c0188"], LOB, "exclusion"))

# ---------------- c0189 ----------------
add(make(
    "What is an Extended Reporting Period endorsement?",
    "An Extended Reporting Period (ERP), also called Tail coverage, is an optional endorsement to a "
    "claims-made insurance policy that gives the policyholder additional time to report claims that occurred "
    "during the policy period but were not reported until after the policy expired. It is a special "
    "endorsement to look out for on any claims-made policy.",
    ["c0188", "c0189"], LOB, "endorsement"))

add(make(
    "When would a client need to buy tail coverage?",
    "Tail coverage is purchased when a claims-made policy is being cancelled or non-renewed. Typical "
    "situations are an insured switching to a carrier that will not pick up the existing retroactive date of "
    "coverage, or an insured who no longer needs the policy because they are out of business.",
    ["c0189"], LOB, "endorsement"))

add(make(
    "Isn't there already an automatic reporting window after a claims-made policy expires?",
    "Yes. Most policies include an automatic 30 to 90 days after policy expiration to report any claims or "
    "incidents that occurred within the policy period but have not yet been reported. The problem is that some "
    "claims take months or even years to develop into formal litigation, and claims-made policies require all "
    "claims to be reported before expiration, so the Extended Reporting Period endorsement extends that "
    "reporting deadline.",
    ["c0189"], LOB, "numeric"))

add(make(
    "Does an Extended Reporting Period extend the coverage itself?",
    "No. It is important to understand that an ERP does not extend policy coverage. If an incident or claim "
    "occurs after policy expiration, the carrier is not picking up the exposure for those claims. The "
    "endorsement only allows additional time to report claims for incidents that occurred during the policy "
    "period but develop into a claim after expiration.",
    ["c0189"], LOB, "exclusion"))

# ---------------- c0190 ----------------
add(make(
    "How long does tail coverage run and what does it cost?",
    "The typical time period to purchase an ERP or tail policy is 1 to 2 years, depending on the industry. The "
    "cost is generally 100% to 150% of the original policy premium.",
    ["c0189", "c0190"], LOB, "numeric"))

add(make(
    "What goes into a complete Professional Liability submission?",
    "Creating a complete submission for Professional Liability / E&O policies normally entails gathering three "
    "things: complete client underwriting information, completed applications including both ACORD forms and "
    "carrier supplements, and three to five years of claim history or loss runs.",
    ["c0190"], LOB, "workflow"))

# ---------------- c0191 ----------------
add(make(
    "What client information do underwriters need for a Professional Liability submission?",
    "Start with the rating exposure, which is revenue, payroll or units, since changes to these each year "
    "change the premium and some policies can be audited, so accurate estimates matter. You also need business "
    "details such as the legal name of the business, mailing address, physical location address if different, "
    "phone number, email address and the date the business was established, plus ownership information "
    "including full name and years of experience. Underwriters will also want the business type and industry, "
    "the specific services offered and how those services are delivered or performed, and the business's risk "
    "management practices.",
    ["c0191"], LOB, "workflow"))

add(make(
    "Does it help to tell the underwriter about the client's risk management practices?",
    "Yes. Underwriters want to know about the business's risk management practices for minimizing claims, and "
    "the more risk management practices the client has in place, the more favorable the premium an underwriter "
    "is likely to provide.",
    ["c0191"], LOB, "workflow"))

# ---------------- c0192 ----------------
add(make(
    "Which ACORD application should I use for a Professional Liability submission?",
    "There is a formal ACORD application form 825 that could be used for Professional Liability submissions, "
    "but most agency management systems cannot generate it or are not programmed to populate its fields the "
    "way they do for General Liability. In practice it is common to use the same ACORD applications used for "
    "General Liability, namely the General ACORD 125 and the General Liability ACORD 126, submitted along with "
    "a carrier supplemental application.",
    ["c0192"], LOB, "form"))

add(make(
    "How should I handle carrier supplemental applications for E&O risks?",
    "Supplemental applications ask more in-depth questions about the insured's operations and risk management "
    "practices, and each one varies by carrier as well as by the industry and the exposure being applied for. "
    "Unless you are highly familiar with the client or have previous applications to reference, it is "
    "recommended that the client complete these applications so the information given to underwriting is as "
    "accurate as possible. Best practice is to contact an underwriter and ask for the appropriate supplemental "
    "for your specific risk, then use that same supplemental across all of your submissions rather than "
    "completing every carrier's version.",
    ["c0192"], LOB, "workflow"))

add(make(
    "How do I get loss runs for a Professional Liability renewal?",
    "As with General Liability, three to five years of loss runs should be obtained and included in your "
    "submission to an underwriter. If it is a renewal and your agency has previously written the coverage, you "
    "can have the loss runs pulled from the carrier website or send an emailed request to the underwriter.",
    ["c0192", "c0193"], LOB, "workflow"))

# ---------------- c0193 ----------------
add(make(
    "It's a new business account and I can't get loss runs. What are my options?",
    "You have three options. Ask the client to obtain copies from their current agent, create a Loss Run "
    "Request letter for the client's signature and send it to their previous carrier, or ask whether "
    "underwriting will accept a No Known Loss Letter if the client cannot obtain loss runs in time and has "
    "verbally confirmed no prior losses. Keep in mind loss runs may simply not exist for a newly formed "
    "business entity or a client who has never needed the coverage, and in that case you just note the fact "
    "to the underwriter in your submission.",
    ["c0193"], LOB, "workflow"))

add(make(
    "What should I do if I see an open claim on my client's loss run?",
    "Review the loss runs before sending them with your submission, because an open claim will likely cause a "
    "carrier to price higher or even refuse to quote. Contact the claim's adjuster for the open claim to find "
    "out the details of the incident, the current status, and when they feel it may come to resolution. Then "
    "discuss the open claim with the client to get their perspective and ask whether any additional risk "
    "management policies have been put in place to avoid similar claims, since that information goes a long "
    "way with an underwriter and gives you the best chance at competitive pricing.",
    ["c0193"], LOB, "workflow"))

# ---------------- c0194 ----------------
add(make(
    "What are the steps in marketing a Professional Liability submission?",
    "The marketing process runs in this order: determine whether you are quoting as a stand-alone or a "
    "package, confirm the policy form and retroactive dates if applicable, create a marketing strategy, market "
    "the submission to the carrier, work with wholesale brokers where needed, and then review and compare the "
    "quotes you receive.",
    ["c0193", "c0194"], LOB, "workflow"))

add(make(
    "Should Professional Liability be written monoline or packaged with the GL?",
    "Professional Liability is generally quoted monoline on a stand-alone policy, but it can be quoted with "
    "the General Liability coverage on the same policy as a package if it meets the carrier's underwriting "
    "guidelines for that industry type. If packaged, it is common for the Professional Liability to carry "
    "different limits and deductibles from the General Liability.",
    ["c0194"], LOB, "compare"))

add(make(
    "If GL and Professional Liability are on one package policy, can they be on different policy forms?",
    "Yes. When the two are packaged together it is common for each to be written on a separate policy form, "
    "for example the General Liability on an Occurrence form and the Professional Liability on a Claims-Made "
    "form. The General Liability and Professional Liability will also have separate Insuring Agreements "
    "following the Declarations section of the policy, and both should be reviewed carefully.",
    ["c0194"], LOB, "form"))

# ---------------- c0195 ----------------
add(make(
    "Why do I have to put the existing retroactive date on the new applications?",
    "Because leaving it off creates real exposure for the client and for your agency. If the expiring policy "
    "is written on a claims-made basis, review the Declarations page and include the retroactive date shown "
    "there on your applications. Not including an existing retroactive date could result in coverage gaps and "
    "unpaid claims for the client, and could further result in a claim being made against you or your agency "
    "for professional negligence.",
    ["c0195"], LOB, "workflow"))

add(make(
    "Why is the marketing strategy for E&O different from standard lines?",
    "Professional Liability and E&O are considered specialized coverages and generally require the review of "
    "an underwriter prior to issuance, so the strategy differs from the normal approach for General Liability "
    "or other standard lines. A practical consequence is that you will very likely need to manually email your "
    "submission to your carrier underwriters rather than being able to quote online.",
    ["c0195", "c0196"], LOB, "compare"))

add(make(
    "How do I build a marketing list for a Professional Liability submission?",
    "Start by referring to your list of existing direct contract carriers as well as the third party "
    "wholesalers your agency works with. Review that list to see whether any of those carriers already write "
    "another line of business for the client, such as General Liability, Auto, Property or Workers "
    "Compensation, and begin your marketing efforts with those carriers first to see if the submission fits "
    "their guidelines, since carriers are more likely to quote when they already write another line for the "
    "client. Then contact the underwriters for your remaining direct carrier contracts to see whether they "
    "have an appetite for the risk.",
    ["c0195"], LOB, "workflow"))

# ---------------- c0196 ----------------
add(make(
    "What do I include in the email submission to the underwriter?",
    "Include the ACORD 125 and 126, loss runs covering five years if available, and the supplemental "
    "application if applicable. In the body of the email add submission details and a cover note describing "
    "the risk, their operations, the services provided, the reason the coverage is needed, target pricing, and "
    "any claim details if applicable. Keep a record of every carrier you submit to inside your agency "
    "management system, both for submission tracking and so you can later show the client a complete list of "
    "your marketing efforts.",
    ["c0196"], LOB, "workflow"))

add(make(
    "At what point should I take an E&O submission to a wholesale broker?",
    "The general rule of thumb is that if you receive three declinations from your standard or direct "
    "carriers, you should submit to a wholesale broker to begin marketing on your behalf to the non-standard "
    "marketplace. Professional Liability and E&O policies can be difficult to place in the standard market "
    "with admitted carriers, and a third party wholesaler gives you access to non-admitted carriers with more "
    "flexible underwriting guidelines. Your agency is likely appointed with one or more wholesalers, so confer "
    "with another member of the agency on which one is the best fit to start with.",
    ["c0196"], LOB, "workflow"))

# ---------------- c0197 ----------------
add(make(
    "What are the best practices for sending a submission to a wholesale broker?",
    "Submit to only one wholesale broker at a time to begin with. Provide a list of the carriers you have "
    "already approached so the wholesaler does not approach the same ones, which would cause declinations "
    "because the submission has already been received. Also request a list of the carriers they intend to "
    "approach and keep that list for future reference inside your agency management system.",
    ["c0196", "c0197"], LOB, "workflow"))

add(make(
    "What if I have to use more than one wholesaler on the same account?",
    "If you need to work with more than one wholesaler, make sure any additional submission includes a full "
    "list of the carriers already approached in your cover note. You do not need to mention the other "
    "wholesaler, but you do need to name the carriers they and you have approached. This prevents a blocked "
    "marketplace or a declination because the submission was already received, and it avoids carrier or "
    "underwriter confusion from duplicate submissions, which signals that the application is being heavily "
    "marketed and that the probability of binding is low, making the underwriter less likely to prioritize "
    "your submission or be aggressive with pricing.",
    ["c0197"], LOB, "workflow"))

# ---------------- c0198 ----------------
add(make(
    "Besides premium, what should I compare across Professional Liability quotes?",
    "Compare the coverage limits to make sure all quotes offer the same limits or note any differences, and "
    "compare deductibles or SIRs, noting which are self-insured retentions versus true deductibles since a "
    "deductible option is generally preferred over an SIR. Check retroactive dates so that, where prior "
    "claims-made coverage was in place, each quote picks up the same retroactive date as the expiring policy "
    "and avoids a gap. Also confirm the policy form type and review the scheduled list of endorsements, asking "
    "for copies of any exclusion endorsement forms you do not recognize or that sound like they may exclude "
    "part or all of the insured's operations.",
    ["c0197", "c0198"], LOB, "workflow"))

add(make(
    "I have a quote from an admitted carrier and a cheaper one from a non-admitted carrier. Which do I bind?",
    "You must take the admitted carrier quote. Coverage can only be bound with a non-admitted carrier if no "
    "other options in the standard marketplace are available.",
    ["c0198"], LOB, "compare"))

add(make(
    "There are inspection, broker and policy fees on the wholesaler's quote. Can those come off?",
    "Yes, you can ask. When you work with a third party wholesaler you will generally see a list of taxes and "
    "fees, and items such as inspection fees, broker fees and policy fees are generally additional fees the "
    "third party broker or wholesaler adds onto the quote as part of their commission. You are able to ask for "
    "these fees to be removed or reduced if they are inflating the premium.",
    ["c0198"], LOB, "numeric"))

# ---------------- c0199 ----------------
add(make(
    "What should I check before binding a Professional Liability policy?",
    "Confirm the effective date for binding, then review for accuracy all policy terms, coverages, limits, "
    "deductibles and the policy form to be bound. Review any carrier quote subjectivities required in order to "
    "bind. Prepare and send for client signature all necessary documents such as the ACORD applications and "
    "supplemental applications, then request coverage be bound with the carrier via email, including all "
    "applicable signed documents and applications. Finally, confirm billing with the carrier.",
    ["c0198", "c0199"], LOB, "workflow"))

add(make(
    "Can my client pay an E&O premium in installments?",
    "Usually not. Most Professional Liability / E&O policies do not offer installment options and must be paid "
    "in full within 20 to 30 days, either on Agency Bill or Direct Bill. You should ask the carrier to confirm "
    "the available billing options upon binding.",
    ["c0199"], LOB, "numeric"))

add(make(
    "What is the policy administration process once Professional Liability coverage is bound?",
    "Once coverage is bound and the carrier has all required signed documentation, you receive the policy from "
    "the carrier, normally as an electronic copy emailed to you, though policies are not automatically issued "
    "and can take 7 to 30 days to arrive. Thoroughly check the policy for accuracy against the bound quote or "
    "binder information, then update your agency management system, bearing in mind it is not common for "
    "Professional Liability policies to download into the system so you will likely need to enter the details "
    "manually. Once you have confirmed the policy is accurate, send it to the client electronically and attach "
    "a record of sending to the agency management system. After the system is updated you can generate a "
    "certificate of insurance as proof of coverage.",
    ["c0199"], LOB, "workflow"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

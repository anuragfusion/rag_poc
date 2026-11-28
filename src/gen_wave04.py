import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make

WAVE = "04"
R = []
add = R.append

# ---------------- c0075 ----------------
add(make(
    "What actually triggers coverage under a claims-made and reported D&O policy?",
    "Coverage is triggered when a claim is made against the insured during the policy "
    "period. It does not matter when the alleged wrongful act occurred; what matters is "
    "when the claim is made. Directors and Officers (D&O) liability is primarily written "
    "on claims-made and reported (CMR) forms for this reason.",
    ["c0075"], "D&O", "definition"))

add(make(
    "What is the retroactive date on a D&O policy and where do I find it?",
    "The retroactive date is the date shown on the declarations page or on a special "
    "endorsement of the policy, and it is the earliest date from which the insured is "
    "covered for claims arising from past acts. Claims arising from acts that occurred "
    "before the retroactive date are typically excluded from coverage, so the date "
    "effectively sets the back edge of the client's protection.",
    ["c0075"], "D&O", "form"))

add(make(
    "Client is cancelling their D&O policy and asking about tail coverage. What is it?",
    "Tail coverage is the Extended Reporting Period (ERP), a special endorsement that "
    "allows insureds to report claims even after the policy has expired or been cancelled. "
    "It gives the insured additional time to report claims for acts that occurred during "
    "the policy period.",
    ["c0075"], "D&O", "endorsement"))

add(make(
    "Explain the difference between Side A, Side B and Side C coverage on a D&O policy.",
    "A Directors and Officers policy generally includes all three. Side A covers individual "
    "directors and officers when the organization is unable or unwilling to indemnify them, "
    "and it is broader in scope than the other parts, often including defense costs, "
    "settlements, judgments and other expenses incurred by the individuals. Side B, also "
    "called company reimbursement coverage, protects the company when it does indemnify its "
    "directors and officers for covered claims. Side C, or entity coverage, protects the "
    "company itself against certain claims such as securities claims, misrepresentation of "
    "financial statements, or shareholders suing the company's directors and officers for "
    "alleged breaches of fiduciary duty.",
    ["c0075"], "D&O", "compare"))

# ---------------- c0076 ----------------
add(make(
    "How are the limits for Side A, B and C shown on a D&O policy?",
    "Limits for those coverages are generally included within the Per Claim limits shown on "
    "the declarations page rather than being scheduled separately. The declarations will show "
    "a Per Claim limit and a Policy Aggregate limit for Directors and Officers Liability.",
    ["c0076"], "D&O", "numeric"))

add(make(
    "What is the difference between the per claim limit and the policy aggregate on a D&O policy?",
    "The per claim limit is the maximum the insurer will pay for each individual claim, while "
    "the policy aggregate is the maximum the insurer will pay for all claims occurring during "
    "the policy period, regardless of how many claims there are. Aggregate limits are typically "
    "higher than per claim limits. It is common to see per claim limits in the range of $1 "
    "million to $10 million, with higher limits available for larger organizations or those "
    "with higher risk profiles, and aggregates ranging from a few million dollars to tens of "
    "millions.",
    ["c0076"], "D&O", "compare"))

add(make(
    "What is a sub-limit on a D&O policy?",
    "A sub-limit is a cap that sits inside the overall policy limit and applies to certain "
    "coverages or types of claims. On a Directors and Officers policy there may be separate "
    "sub-limits for defense costs, settlements and judgments, so those items cannot erode the "
    "full policy limit without restriction.",
    ["c0076"], "D&O", "definition"))

add(make(
    "What factors cause D&O limits to vary from one account to another?",
    "Limits vary depending on factors such as the size of the organization, the industry, the "
    "risk profile and the specific policy terms. A larger organization or one with a higher "
    "risk profile may need higher limits than the common per claim range of $1 million to $10 "
    "million.",
    ["c0076"], "D&O", "numeric"))

# ---------------- c0077 ----------------
add(make(
    "On a D&O policy, what is the practical difference between a deductible and an SIR?",
    "Both make the insured responsible for a portion of the payments on each claim, but they "
    "work differently. With a deductible the carrier will normally begin defending the claim "
    "right away and then bill the insured separately later to recoup the deductible, which "
    "prevents delays in resolving the claim. With a Self-Insured Retention (SIR) the insured "
    "must pay all expenses out of pocket immediately until the SIR amount is satisfied before "
    "the carrier pays anything.",
    ["c0077"], "D&O", "compare"))

add(make(
    "What range of deductible or SIR should I expect to see on a D&O quote?",
    "Typical deductible or SIR amounts on Directors and Officers policies have a very broad "
    "range, anywhere from $5,000 to $250,000. Where an account lands in that range depends on "
    "the industry, the claim history and the policy limits being provided.",
    ["c0077"], "D&O", "numeric"))

add(make(
    "Can other management liability coverages be added onto a D&O policy?",
    "Yes. Directors and Officers Liability can be written stand-alone or it can carry "
    "endorsement options that package other common management liability coverages. Those "
    "include Fiduciary Liability for claims arising from breaches of fiduciary duty such as "
    "mismanagement of employee benefit plans, Employment Practices Liability (EPL) for "
    "wrongful termination, discrimination, harassment and retaliation, Cyber Liability for "
    "directors' and officers' liability arising from cybersecurity breaches or data privacy "
    "violations, and Crime coverage.",
    ["c0077"], "D&O", "endorsement"))

add(make(
    "Why would a client add crime coverage to their D&O policy?",
    "Crime coverage protects against financial losses resulting from crimes such as theft, "
    "embezzlement, fraud or forgery committed by employees or third parties. Combined with "
    "Directors and Officers coverage it provides an extra layer of protection against internal "
    "dishonesty or fraudulent acts that may impact the company's financial standing.",
    ["c0077"], "D&O", "endorsement"))

# ---------------- c0078 ----------------
add(make(
    "What does Kidnap and Extortion coverage add to a D&O program?",
    "Kidnap and Extortion (K&R) coverage safeguards individuals and companies against the risks "
    "associated with kidnapping, extortion or hijacking. Including it with Directors and "
    "Officers coverage helps mitigate potential threats to directors and officers by ensuring "
    "financial support and professional assistance in managing crisis situations.",
    ["c0078"], "D&O", "endorsement"))

add(make(
    "What topics does Part 2 of the D&O course cover?",
    "Part 2 covers the account management functions for Directors and Officers Liability, "
    "including underwriting requirements, application requirements, marketing submissions to "
    "carriers, quote comparison, certificates of insurance, claim reporting and claim examples. "
    "The goal is to understand how to prepare a submission, obtain and review quotes, and "
    "handle general servicing tasks.",
    ["c0078"], "D&O", "workflow"))

# ---------------- c0079 ----------------
add(make(
    "What is the primary rating exposure for a D&O policy?",
    "Estimated sales or revenue is the primary rating exposure used to determine the premium, "
    "and changes to that figure each year will result in changes to the premium. The number of "
    "directors and officers for the company can also be a primary rating exposure, and some "
    "carriers require a full list of names on their applications or even resumes and an "
    "explanation of background experience.",
    ["c0079"], "D&O", "definition"))

add(make(
    "Why does a D&O underwriter want financial statements?",
    "Financial statements for the most recent calendar year are required to show the company's "
    "financial strength, stability and ability to handle potential claims. They are part of the "
    "standard client information collected for a Directors and Officers submission.",
    ["c0079"], "D&O", "workflow"))

add(make(
    "What client information do I need to gather before building a D&O submission?",
    "Typically you need estimated sales or revenue, the number of directors and officers, "
    "financial statements for the most recent calendar year, and business details including "
    "the legal name of the business, mailing address, physical location address if different, "
    "phone number, email address and the date the business was established. Underwriters also "
    "need the business type and the industry in which it operates.",
    ["c0079"], "D&O", "workflow"))

# ---------------- c0080 ----------------
add(make(
    "Is there an ACORD application specifically for Directors and Officers?",
    "There is technically a Directors and Officers ACORD application form, but it is not "
    "typically used when creating a submission. Instead most carriers require a general ACORD "
    "125 form along with a supplemental application completed for submission purposes.",
    ["c0080"], "D&O", "form"))

add(make(
    "Do I need to fill out a separate supplemental application for every D&O carrier?",
    "Not for quoting purposes. Each supplemental application varies by carrier, but carriers "
    "generally accept almost any supplemental application for general underwriting and quoting, "
    "so for efficiency it is recommended to have one supplemental application completed by the "
    "client. Once coverage is bound a carrier may then require its own specific supplemental "
    "application to be completed and signed.",
    ["c0080"], "D&O", "form"))

add(make(
    "The client's expiring D&O is claims-made. What do I have to carry onto the new applications?",
    "Include the existing retroactive date on all applications. Where coverage has previously "
    "been written on a claims-made policy, the current retroactive date is part of the "
    "underwriting information that must be captured and carried forward.",
    ["c0080"], "D&O", "workflow"))

add(make(
    "Where should I send a D&O submission first?",
    "Start by sending the submission to any direct contract carrier that currently provides "
    "coverage for the client on other lines of business, because carriers are more likely to "
    "consider writing the coverage or to price it more competitively when they already have an "
    "established relationship with the client. Next consider any other direct carrier contracts "
    "within the agency before approaching any wholesale or third-party brokers. Quoting "
    "Directors and Officers Liability can be done online or through direct submission to an "
    "underwriter.",
    ["c0080"], "D&O", "workflow"))

# ---------------- c0081 ----------------
add(make(
    "What documents go in the email when I market a D&O submission?",
    "Send the ACORD 125 application, the carrier supplement, five years of loss runs if "
    "available, and the most recent year's financial statement.",
    ["c0081"], "D&O", "form"))

add(make(
    "How many declinations before I take a D&O risk to a wholesaler?",
    "The general rule of thumb is that if you receive three declinations from your "
    "standard or direct carriers, you should submit to a wholesale broker. Directors and "
    "Officers policies can be difficult to place in the standard admitted marketplace, and a "
    "third-party wholesaler gives access to both admitted and non-admitted carriers with more "
    "flexible underwriting guidelines.",
    ["c0081"], "D&O", "numeric"))

add(make(
    "What are the best practices for sending a D&O submission to a wholesale broker?",
    "Submit to only one wholesale broker at a time to begin with. Provide a list of the "
    "carriers you have already approached so the wholesaler does not approach the same ones, "
    "which prevents declinations caused by the submission already having been sent in by you. "
    "Then request a list of the carriers they intend to approach and keep that list for future "
    "reference inside your agency management system. If your agency is appointed with more than "
    "one wholesaler, confer with another member of the agency on which one may be the best fit "
    "to start with.",
    ["c0081", "c0082"], "D&O", "workflow"))

# ---------------- c0082 ----------------
add(make(
    "I need to use a second wholesaler on a D&O account. What do I put in the cover note?",
    "Include a full list of the carriers already approached in your cover note. You do not need "
    "to mention the other wholesaler's name, but you do need to mention the carriers approached "
    "by them and by you. This keeps the marketing process organized and prevents duplicate "
    "submissions and confusion for carrier underwriters.",
    ["c0082"], "D&O", "workflow"))

add(make(
    "How do I make sure competing D&O quotes are apples-to-apples?",
    "Compare coverage limits and note any differences, compare deductibles or SIRs and note "
    "which are self-insured retentions rather than true deductibles since a deductible option is "
    "generally preferred, and confirm the quotes pick up the same retroactive date as the "
    "expiring policy so there is no gap. Where retroactive dates do not apply, check whether the "
    "quote includes prior acts wording so incidents before inception are covered. Also note "
    "whether the form is occurrence or claims-made, and review the scheduled list of "
    "endorsements. If you find significant differences, go back to the carrier underwriters and "
    "ask for revisions so you can present matching terms to the client.",
    ["c0082", "c0083"], "D&O", "workflow"))

add(make(
    "What should I do about exclusion endorsements listed on a D&O quote?",
    "A scheduled list of endorsements should be provided on the quote. Read over the list and "
    "ask to see copies of any exclusion endorsement forms that you do not recognize or that "
    "sound like they may be excluding parts or all of the insured's business operations.",
    ["c0082"], "D&O", "exclusion"))

# ---------------- c0083 ----------------
add(make(
    "Which certificate form is used for D&O, and how do I show the coverage on it?",
    "Directors and Officers Liability is always issued on the ACORD 25 form. Because it is a "
    "specialty coverage, it has to be manually typed into the empty space left open under the "
    "Umbrella section of the certificate, including the line of business description, policy "
    "number, effective and expiration dates, and the per claim and aggregate limits. You also "
    "manually type the insurer letter (A, B, C, D, E or F) that matches the carrier underwriting "
    "company in the upper right-hand corner.",
    ["c0083"], "D&O", "form"))

add(make(
    "Is D&O normally requested on certificates of insurance?",
    "No. It is not common for Directors and Officers coverage to be requested or shown on a "
    "certificate of insurance, other than the initial proof of insurance issued to the client "
    "upon binding coverage for the policy.",
    ["c0083"], "D&O", "form"))

add(make(
    "What do I need to get right in the insurer information block on a D&O certificate?",
    "Make sure the insurer information shows the underwriting company and not the parent name "
    "of the carrier, and that the NAIC number matches that underwriting company. The location "
    "address shown is not the mailing address; it should evidence the location to which coverage "
    "applies. The certificate also needs the named insured, the certificate holder name and "
    "address, and the electronic signature of the licensed producer.",
    ["c0083"], "D&O", "form"))

add(make(
    "Should a client report a D&O incident that has not become a lawsuit yet?",
    "Yes, that is encouraged as best practice. Clients should put the carrier on notice for any "
    "potential incident they feel may give rise to a formal written claim in the future, which "
    "gives the carrier time to provide interventions that could lessen the severity or to "
    "perform a thorough investigation while the details are fresh. Claims reporting itself is "
    "typically handled by the agent directly to the carrier after receiving notice of a claim "
    "from the client.",
    ["c0083", "c0084"], "D&O", "workflow"))

# ---------------- c0084 ----------------
add(make(
    "A public company overstated its revenue and shareholders filed a class action. Does D&O respond?",
    "Yes. Where a publicly traded company releases a misleading financial statement overstating "
    "its revenue and financial performance, and shareholders file a class-action lawsuit alleging "
    "securities fraud and seeking damages for the decline in stock value, the insurance company "
    "would assess the claim, provide a defense for the directors and officers named in the "
    "lawsuit, and cover the costs of settlement or judgment if they are found liable for the "
    "securities fraud.",
    ["c0084"], "D&O", "scenario"))

add(make(
    "Donors are suing a nonprofit board for misusing donations. Is that a D&O claim?",
    "Yes. Where the board of directors of a nonprofit is accused of mismanaging funds and "
    "diverting donations for personal gain, and donors and beneficiaries file suit alleging "
    "breach of fiduciary duty and seeking restitution for the misappropriated funds, the "
    "insurance company would evaluate the claim, provide a defense for the directors and "
    "officers, and cover the costs of settlement or judgment if they are found liable for the "
    "breach of fiduciary duty.",
    ["c0084"], "D&O", "scenario"))

add(make(
    "Shareholders are suing our directors over a data breach. Would D&O pick that up?",
    "It could be covered under the Directors and Officers policy. In a scenario where a major "
    "data breach compromises sensitive customer information and shareholders sue the directors "
    "and officers alleging a failure to implement adequate cybersecurity measures and a delayed "
    "or mishandled response leading to significant financial losses and reputational damage, the "
    "claim involves allegations of mismanagement and negligence by the directors and officers in "
    "handling the cybersecurity incident, which is what brings it within the D&O policy.",
    ["c0084"], "D&O", "scenario"))

# ---------------- c0085 ----------------
add(make(
    "Are D&O policies audited at the end of the term?",
    "No, Directors and Officers policies are not generally audited at the end of the policy "
    "term.",
    ["c0085"], "D&O", "workflow"))

add(make(
    "When would a mid-term endorsement be issued on a D&O policy?",
    "It is extremely rare for mid-term endorsements to be issued on a Directors and Officers "
    "policy. The only possible scenarios are an increase to limits if required by contract, a "
    "change of mailing address, or a mid-term cancellation.",
    ["c0085"], "D&O", "endorsement"))

# ---------------- c0086 ----------------
add(make(
    "What is Employment Practices Liability Insurance?",
    "Employment Practices Liability Insurance (EPLI) is a type of liability insurance that "
    "provides coverage to businesses against claims made by employees, former employees or job "
    "applicants alleging wrongful employment practices. Those practices can include "
    "discrimination based on age, race, gender or disability, sexual harassment, wrongful "
    "termination and retaliation. EPLI policies typically cover legal fees, settlements and "
    "judgments associated with these types of claims.",
    ["c0086"], "EPLI", "definition"))

add(make(
    "What does third-party EPLI cover?",
    "Third-party Employment Practices Liability Insurance covers businesses against claims of "
    "wrongful acts committed by an employee or manager that affect third-party individuals or "
    "entities such as customers, vendors or suppliers. This can include claims of harassment, "
    "discrimination or other violations of employment laws.",
    ["c0086"], "EPLI", "definition"))

add(make(
    "Which of my clients actually need EPLI?",
    "The short answer is that any company that carries employees should have Employment "
    "Practices Liability coverage. From small businesses to large corporations, any organization "
    "that hires workers is exposed to the risk of employment-related claims ranging from "
    "allegations of wrongful termination and discrimination to harassment and retaliation. Even "
    "companies with the best employment practices are not immune, because misunderstandings can "
    "occur and disgruntled employees may file lawsuits regardless of their merit.",
    ["c0086", "c0087"], "EPLI", "scenario"))

# ---------------- c0087 ----------------
add(make(
    "Why isn't EPLI only about claims brought by employees?",
    "EPL insurance matters for third-party claims as well as first-party employee claims. A "
    "business might face a lawsuit from a customer, client or vendor who alleges harassment or "
    "discrimination by an employee. Without EPL coverage the business would have to bear the "
    "costs of defending against such a claim and any potential settlement or judgment itself.",
    ["c0087"], "EPLI", "scenario"))

add(make(
    "How do I explain to a client why EPLI is worth buying when they think their HR is solid?",
    "Even unfounded claims cost money. The modern workplace is governed by a complex web of laws "
    "and regulations protecting employees' rights, and any perceived violation can lead to a "
    "lawsuit regardless of the merit of the claim, such as a disgruntled employee alleging "
    "wrongful termination or discrimination, or a job applicant claiming unfair hiring practices. "
    "The cost of legal defense can be substantial and the business may also face large "
    "settlements or judgments, which without EPL insurance would have to be borne by the business "
    "and could threaten its financial stability. Such lawsuits can also cause significant "
    "reputational damage, which can be even more detrimental in the long run.",
    ["c0087"], "EPLI", "scenario"))

# ---------------- c0088 ----------------
add(make(
    "How is an EPLI policy structured?",
    "Like other liability policies, Employment Practices Liability policies typically include "
    "sections on declarations, definitions, insuring agreements, exclusions, conditions, and "
    "limits and deductibles. The structure is tailored to the specific risks associated with "
    "employment-related claims, so there are some key differences that set EPL policies apart "
    "from other liability forms.",
    ["c0088"], "EPLI", "definition"))

add(make(
    "What information appears in the declarations section of an EPLI policy?",
    "The declarations section sits at the beginning of the policy and shows carrier information, "
    "the policy number, insured information such as the named insured and mailing address, agent "
    "information, policy term dates, limits and deductible information, premium, the location "
    "schedule, and the retroactive date. The retroactive date is only applicable to claims-made "
    "policies.",
    ["c0088"], "EPLI", "form"))

add(make(
    "What is the insuring agreement doing on an EPLI policy?",
    "The insuring agreement identifies the policy form type and outlines the core coverage "
    "provided by the carrier. On an EPL policy it sets out the terms and conditions for "
    "triggering coverage as well as the definitions and exclusions, all of which play an "
    "important role in understanding what the policy intends to cover and what it will not.",
    ["c0088", "c0089"], "EPLI", "definition"))

# ---------------- c0089 ----------------
add(make(
    "Why are some words bolded in an EPLI insuring agreement?",
    "Bolded wording signals that a definition exists for that word or phrase elsewhere in the "
    "policy, which will provide more clarification. Paying attention to bolded wording within the "
    "first few paragraphs of an insuring agreement is key to understanding what the policy "
    "actually covers.",
    ["c0089"], "EPLI", "form"))

add(make(
    "Are EPLI policies claims-made or occurrence?",
    "EPLI policies are typically written on a claims-made basis, meaning they cover claims made "
    "during the policy period regardless of when the wrongful act occurred. That is different "
    "from occurrence-based policies, which cover claims arising from incidents that occur during "
    "the policy period regardless of when the claim is made. Many EPLI policies also carry a "
    "retroactive date, which is the earliest date for which a wrongful act is covered.",
    ["c0089"], "EPLI", "compare"))

add(make(
    "What is nose coverage on an EPLI policy?",
    "Nose coverage is prior acts coverage. It is an endorsement that provides coverage for claims "
    "arising from wrongful acts that occurred before the policy's inception date but were not "
    "known at the time the policy was issued. It may carry a date, the same as retroactive "
    "coverage, or it may be open-ended to include any unknown incidents prior to policy "
    "inception.",
    ["c0089"], "EPLI", "endorsement"))

add(make(
    "What does the third-party coverage endorsement add to an EPLI policy?",
    "It extends the policy's coverage to include claims made by non-employees, such as customers "
    "or vendors, alleging harassment or discrimination.",
    ["c0089"], "EPLI", "endorsement"))

# ---------------- c0090 ----------------
add(make(
    "Does wage and hour defense cost coverage pay a wage and hour settlement?",
    "No. Wage and Hour Defense Cost Coverage is an endorsement that provides coverage for defense "
    "costs related to claims alleging violations of wage and hour laws, and it typically does not "
    "cover settlements or judgments.",
    ["c0090"], "EPLI", "endorsement"))

add(make(
    "When would a client buy an Extended Reporting Period on their EPLI policy?",
    "An Extended Reporting Period (ERP), or tail coverage, is purchased when a claims-made policy "
    "is being cancelled or non-renewed, either because the insured is switching to a carrier that "
    "will not pick up the retroactive date of coverage, or because the insured no longer needs "
    "the policy as they are going out of business. It is an optional endorsement that gives the "
    "policyholder additional time to report claims that occurred during the policy period but "
    "were not reported until after the policy expired.",
    ["c0090"], "EPLI", "endorsement"))

add(make(
    "If my client buys tail coverage, are new incidents after expiration covered?",
    "No. An Extended Reporting Period does not extend policy coverage, so if an incident or claim "
    "occurs after policy expiration the carrier is not picking up the exposure for those claims. "
    "The ERP only allows additional time to report claims for incidents that occurred during the "
    "policy period but later develop into a claim after policy expiration.",
    ["c0090"], "EPLI", "exclusion"))

# ---------------- c0091 ----------------
add(make(
    "Stand-alone EPLI or EPLI on a package: which should I recommend?",
    "Stand-alone policies often provide more comprehensive coverage because they are specifically "
    "designed to cover employment-related risks and can be tailored to the unique needs of the "
    "business, and they may offer higher limits and cover a broader range of claims. The drawback "
    "is that they can be more expensive and may require a more detailed underwriting process. "
    "Package policies, which include general liability, property and other coverages alongside "
    "EPLI, can be a more cost-effective way to buy, but EPLI coverage is more limited on a "
    "package, with lower limits, fewer covered claim types and more exclusions.",
    ["c0090", "c0091"], "EPLI", "compare"))

add(make(
    "What EPLI limits are typically available on a package versus a stand-alone policy?",
    "Employment Practices Liability limits show a per claim and a policy aggregate, and the range "
    "available depends on how the coverage is written. On a package policy with other coverages "
    "such as general liability and property, limits generally range from $5,000 to $25,000. On a "
    "stand-alone policy limits start much higher, which is why smaller limits are only available "
    "when the coverage is included in a package.",
    ["c0091"], "EPLI", "numeric"))

add(make(
    "What starting EPLI limit should I be recommending to a business?",
    "The recommended starting limit for any business is $100,000, because of the increasing costs "
    "of defense and the greater frequency of litigation today.",
    ["c0091"], "EPLI", "numeric"))

add(make(
    "What deductible range is common on an EPLI policy?",
    "It is common for Employment Practices Liability policies to have deductibles ranging from "
    "$5,000 to $25,000. That can be higher or lower depending on the industry and the claim "
    "history of the account.",
    ["c0091"], "EPLI", "numeric"))

# ---------------- c0092 ----------------
add(make(
    "My EPLI quote shows a self-insured retention instead of a deductible. What changes for my client?",
    "The client's cash flow changes. With a Self-Insured Retention (SIR) the insured is required "
    "to pay all expenses out of pocket immediately until the SIR amount is satisfied before the "
    "carrier will pay any expense. With a deductible the carrier will normally begin defending "
    "the claim right away and then bill the insured separately at a later date to recoup the "
    "deductible, which prevents delays in the claim resolution process. Both mechanisms are "
    "designed to make the insured responsible for a portion of the payments on each claim.",
    ["c0092"], "EPLI", "compare"))

add(make(
    "What kinds of employment claims does an EPLI policy cover?",
    "An EPLI policy covers employment-related claims made by employees, former employees or job "
    "applicants against an employer. Coverages that can be included are discrimination based on "
    "race, gender, age, disability, religion or national origin; harassment including sexual "
    "harassment, hostile work environment and quid pro quo harassment; retaliation such as an "
    "employee being terminated or demoted after making a complaint or reporting illegal activity; "
    "and wrongful termination, including termination in violation of a contract, termination "
    "based on discriminatory reasons, or termination in violation of public policy.",
    ["c0092"], "EPLI", "definition"))

add(make(
    "Does EPLI cover breach of contract or emotional distress claims from an employee?",
    "Both can be included. Breach of contract coverage can respond to claims such as failure to "
    "pay wages or benefits, breach of non-compete agreements or breach of confidentiality "
    "agreements. Infliction of emotional distress coverage can respond to intentional or reckless "
    "infliction of emotional distress.",
    ["c0092", "c0093"], "EPLI", "scenario"))

# ---------------- c0093 ----------------
add(make(
    "A candidate we passed over says we didn't hire her for discriminatory reasons. Is that an EPLI claim?",
    "Yes, refusal to hire is one of the coverages that can be included in an EPLI policy. It "
    "responds where a potential candidate felt they were not hired for a discriminatory reason, "
    "or because of favoritism toward another candidate who had fewer qualifications.",
    ["c0093"], "EPLI", "scenario"))

add(make(
    "How does EPLI treat wage and hour claims?",
    "The policy does not pay the actual wages or overtime amounts on wage and hour claims such as "
    "failure to pay minimum wage or overtime, or misclassification of employees as exempt. It is "
    "normal for this coverage to be excluded but to include defense-only costs for wage and hour "
    "related claims.",
    ["c0093"], "EPLI", "exclusion"))

add(make(
    "Besides discrimination and harassment, what else can an EPLI policy pick up?",
    "An EPLI policy can also cover invasion of privacy such as intrusion into an employee's "
    "private life, disclosure of private information or false light invasion of privacy; libel "
    "and slander such as false or damaging statements made by an employer about an employee; "
    "violation of civil rights such as violations of the Americans with Disabilities Act (ADA), "
    "the Family and Medical Leave Act (FMLA) or the Fair Labor Standards Act (FLSA); punitive "
    "damages awarded in connection with covered claims; and workplace violence, meaning physical "
    "violence, threats of violence or other violent acts committed by an employee or third party.",
    ["c0093"], "EPLI", "definition"))

add(make(
    "What is the difference between first-party and third-party EPLI coverage?",
    "First-party coverage pertains to claims made by employees of the company against the company "
    "itself or its other employees, including allegations of wrongful termination, discrimination, "
    "harassment and retaliation. Third-party coverage pertains to claims made by individuals who "
    "are not employees but interact with the company in some capacity, such as customers, clients, "
    "vendors or visitors; for example, if a customer alleges that an employee harassed them, that "
    "falls under third-party coverage.",
    ["c0093"], "EPLI", "compare"))

# ---------------- c0094 ----------------
add(make(
    "My client has EPLI on their package policy. Do they have third-party coverage?",
    "Probably not, because third-party coverage is often not included in package policies that "
    "include EPLI. That matters because businesses interact with numerous third parties and any of "
    "those interactions could give rise to a claim; without third-party coverage the business "
    "would have to bear the costs of defending the claim and any potential settlement or judgment.",
    ["c0094"], "EPLI", "exclusion"))

add(make(
    "What drives the premium on an EPLI policy?",
    "The primary rating exposure for Employment Practices Liability is the number of full-time and "
    "part-time employees. Any change in the number of employees will affect the premium each year "
    "at renewal.",
    ["c0094"], "EPLI", "definition"))

add(make(
    "What is covered in Part 2 of the EPLI training?",
    "Part 2 covers the account management and special servicing requirements for Employment "
    "Practices Liability, including creating submissions, required underwriting information, "
    "marketing and reviewing quotes, binding coverage, policy issuance, certificates of insurance "
    "and claims reporting.",
    ["c0094", "c0095"], "EPLI", "workflow"))

# ---------------- c0095 ----------------
add(make(
    "What makes a complete EPLI submission?",
    "A complete submission for an Employment Practices Liability policy normally entails three "
    "things: complete client underwriting information, completed applications including both the "
    "ACORD forms and supplements, and five years of claim history loss runs.",
    ["c0095"], "EPLI", "workflow"))

add(make(
    "What client underwriting information do I need for an EPLI submission?",
    "You need the number of employees, which is the primary rating exposure used to determine "
    "premium and which will change the premium each year as it changes; business details "
    "including the legal name of the business, mailing address, physical location address if "
    "different, phone number, email address and the date the business was established; and the "
    "business type and industry the business operates in.",
    ["c0095"], "EPLI", "workflow"))

add(make(
    "Why is the underwriter asking for the client's employee handbook on an EPLI submission?",
    "The employee handbook may be required by the underwriter in order to show the business has "
    "formal written employment policies in place to prevent employment-related disputes. It is "
    "part of the client information typically required for an Employment Practices Liability "
    "submission, along with the retroactive date if prior claims-made coverage is in place.",
    ["c0095", "c0096"], "EPLI", "workflow"))

# ---------------- c0096 ----------------
add(make(
    "Which ACORD applications are used for EPLI?",
    "It is common for the same ACORD applications used in General Liability to be used for "
    "Employment Practices Liability, which are the general ACORD 125 and the General Liability "
    "ACORD 126 forms. Most carriers will also request a completed supplemental application that "
    "asks deeper questions about the business's hiring and human resource practices.",
    ["c0096"], "EPLI", "form"))

add(make(
    "How should I handle the EPLI supplemental application across multiple carriers?",
    "Each supplemental application varies by carrier as well as by industry and the exposure being "
    "applied for, so it is best practice to contact an underwriter and ask which supplemental is "
    "appropriate for your specific risk. You can then use that same supplemental for all "
    "submissions instead of completing each carrier's own version.",
    ["c0096"], "EPLI", "workflow"))

add(make(
    "If I quote EPLI inside a package, what do I need to watch for?",
    "Employment Practices Liability is generally quoted monoline on a stand-alone policy, but when "
    "it is quoted as part of a package it is common for the EPLI to carry different limits, "
    "deductibles and policy form than the rest of the package. Review the EPLI coverage carefully "
    "before beginning your marketing process, and keep in mind that EPLI on a package will be "
    "limited, will generally only include first-party coverage, and will have lower available "
    "limits.",
    ["c0096"], "EPLI", "compare"))

# ---------------- c0097 ----------------
add(make(
    "What happens if I leave the existing retroactive date off an EPLI application?",
    "Not including an existing retroactive date in your applications could result in coverage gaps "
    "and unpaid claims for the client, and could further result in a claim being made against you "
    "or your agency for professional negligence. When quoting EPLI that is currently written on a "
    "claims-made basis, review the declarations page and include the retroactive date shown on "
    "your applications.",
    ["c0096", "c0097"], "EPLI", "workflow"))

add(make(
    "Can I bind EPLI straight through a carrier portal?",
    "Generally not without a referral. Quoting Employment Practices Liability can be done online "
    "or through direct submission to an underwriter, and it is common for carriers to offer online "
    "quoting through their portals, but since EPLI is considered a specialized coverage, online "
    "submissions will generally require referral to an underwriter for approval before binding.",
    ["c0097"], "EPLI", "workflow"))

add(make(
    "What do I email the underwriter with an EPLI submission?",
    "Include the ACORD 125 and 126, loss runs covering five years if available, the supplemental "
    "application if applicable, and submission details with a cover note in the body of the email "
    "describing the risk, the client's operations, services provided, the reason the coverage is "
    "needed, target pricing and any claim details if applicable.",
    ["c0097"], "EPLI", "form"))

# ---------------- c0098 ----------------
add(make(
    "Why should I log every EPLI carrier I submit to in the agency management system?",
    "Keeping a record of all carriers you submit to serves two purposes: submission tracking, and "
    "future reference so you can show the client a complete list of your marketing efforts.",
    ["c0098"], "EPLI", "workflow"))

add(make(
    "Other than premium, what should I compare across EPLI quotes?",
    "Compare the coverage limits and note any differences; compare deductibles or SIRs, noting "
    "which are SIR options versus true deductibles, since a deductible option is generally "
    "preferred over an SIR; confirm the quotes pick up the same retroactive date as the expiring "
    "policy if prior claims-made coverage was in place, to avoid gaps; check for prior acts wording "
    "where retroactive dates do not apply; note whether the policy is written on an occurrence or "
    "claims-made form; and review the scheduled list of endorsements, asking for copies of any "
    "exclusion endorsement forms you do not recognize.",
    ["c0098"], "EPLI", "compare"))

add(make(
    "Walk me through binding an EPLI policy.",
    "Confirm the effective date for binding, then review all policy terms, coverages, limits, "
    "deductibles and the policy form to be bound for accuracy. Review any carrier quote "
    "subjectivities needed in order to bind; for EPLI a copy of the handbook will generally be "
    "required. Prepare and send all necessary documents, such as the ACORD applications and "
    "supplemental applications, for client signature. Then request coverage to be bound with the "
    "carrier via email, including all applicable signed documents and applications, and confirm "
    "carrier billing.",
    ["c0098", "c0099"], "EPLI", "workflow"))

# ---------------- c0099 ----------------
add(make(
    "How long does it take to receive an EPLI policy from the carrier after binding?",
    "Electronic copies are normally emailed to you by the carrier, but they are not automatically "
    "issued and can take 7 to 30 days before you receive them. Once received you should thoroughly "
    "review the policy for accuracy against the bound quote or binder information.",
    ["c0099"], "EPLI", "workflow"))

add(make(
    "Will an EPLI policy download into my agency management system?",
    "It is not common for Employment Practices Liability policies to download into the agency "
    "management system, so you will likely need to manually update the policy details. Once you "
    "have confirmed the policy is accurate, send it to the client electronically and attach the "
    "record of sending to the agency management system.",
    ["c0099"], "EPLI", "workflow"))

add(make(
    "Why doesn't EPLI populate onto the certificate of liability automatically?",
    "Because Employment Practices Liability is considered a specialty coverage, most agency "
    "management systems will not populate the coverages from the ACORD form onto the certificate "
    "of liability. You will likely need to manually enter it into the blank space left for "
    "specialty coverages at the bottom of the certificate. The certificate can be generated once "
    "the agency management system is updated, and sent to third parties as required or requested.",
    ["c0099"], "EPLI", "form"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

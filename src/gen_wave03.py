import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make

WAVE = "03"
R = []
add = R.append

# ---------------------------------------------------------------- c0050 Crime
add(make(
    "How do Crime limits and deductibles differ when the coverage sits on a BOP versus a stand-alone policy?",
    "Limits and deductibles vary with how the Crime coverage is placed. When written on a BOP (Business Owners Policy), "
    "Crime coverage is usually capped at $100,000, with typical deductibles of $500 or $1,000. When it is written "
    "stand-alone or packaged with other management liability policies, the limits are higher, commonly $500,000 or "
    "$1,000,000, and the deductibles rise accordingly to $5,000 or more.",
    ["c0050"], "Crime", "compare"))

add(make(
    "Which client information drives the premium on a Crime submission?",
    "The first three items on the typical submission list are the primary rating factors, and a change to any one of "
    "them will change the premium: number of employees, revenue, and asset value. Number of employees is the primary "
    "rating exposure; revenue may be required so the underwriter can see the business has formal written employment "
    "policies in place to prevent employment-related disputes; and asset value matters because a business holding "
    "large sums of cash or valuable assets such as art and jewelry will be rated on the value of those assets.",
    ["c0050"], "Crime", "numeric"))

add(make(
    "Which ACORD form do I use for a Crime application, and do I always need a supplemental?",
    "The ACORD 141 form is used for Crime applications. When Crime is written on a stand-alone policy or packaged with "
    "other management liability policies, most carriers will also require a completed supplemental application, and the "
    "supplemental varies by carrier, by industry, and by the type of exposure coverage is being applied for. If you are "
    "rating Crime online to be included with a BOP policy, applications are not generally required.",
    ["c0050"], "Crime", "form"))

# ---------------------------------------------------------------- c0051 Crime
add(make(
    "Why do Crime underwriters ask whether a client's financials are audited internally or by an outside firm?",
    "Carriers ask about risk management controls because they prefer a third-party firm over internal audits for checks "
    "and balances purposes. When an outside firm handles the financials it is harder for employee dishonesty to occur, "
    "so the answer to that question affects how the underwriter views the risk.",
    ["c0051"], "Crime", "workflow"))

add(make(
    "What audit frequency does a Crime underwriter usually want to see?",
    "For financial audits, annually is usually acceptable, although larger firms tend to perform quarterly audits. For "
    "inventory, quarterly audits are usually acceptable. Carriers ask this on ACORD forms, supplementals and online "
    "rating to understand how often the financial accounts or inventory are actually being checked.",
    ["c0051"], "Crime", "numeric"))

add(make(
    "The application asks whether the person who reconciles the bank accounts also handles deposits. Why does that matter?",
    "The carrier wants to confirm that the individual who reconciles bank accounts does not also handle bank deposits, "
    "which is a risk management separation-of-duties question. For a small business with ten employees or less this is "
    "less of an issue, so a negative answer from a very small account is not treated the same way.",
    ["c0051"], "Crime", "workflow"))

# ---------------------------------------------------------------- c0052 Crime
add(make(
    "Why would a Crime carrier care whether employees and officers take vacations?",
    "Carriers want to confirm that employees, including officers of the company, are required to take vacations each "
    "year. The stated reason is to promote mental health and to prevent executives from becoming overworked, which "
    "could lead to an increased potential for claims.",
    ["c0052"], "Crime", "workflow"))

add(make(
    "I'm quoting a Crime account that is currently written claims-made. What do I have to pull off the expiring policy?",
    "Review the Declarations page and include the Retroactive date shown there on your applications. Failing to include "
    "an existing Retroactive date could result in coverage gaps and unpaid claims for the client, and could further "
    "result in a claim being made against you or your agency for professional negligence.",
    ["c0052"], "Crime", "workflow"))

add(make(
    "Which ACORD certificate form should Crime coverage be shown on?",
    "The proper way to evidence Crime coverage is on an ACORD 24 Property form. If the coverage is written on a bond, "
    "such as ERISA or third-party Crime, it can be issued on a Liability ACORD 25 form instead, and agencies do vary in "
    "their methods of showing evidence of coverage. Note that most agency management systems will not automatically "
    "populate Crime coverage from an ACORD application, so you will likely have to manually type in the policy "
    "information, limits and deductibles.",
    ["c0052"], "Crime", "form"))

# ---------------------------------------------------------------- c0053 Cyber
add(make(
    "What is cyber liability risk?",
    "Cyber Liability (Cyber) refers to the potential for harm, loss, or disruption to an organization's information "
    "systems, networks, and digital assets due to cyber threats. Those threats can arise from hackers, malicious "
    "software, insider threats, and human error, and the risk encompasses incidents such as data breaches, network "
    "disruptions, unauthorized access, and data loss. Cyber policies typically provide coverage for both first-party "
    "and third-party losses, such as lost income, damage to computer systems or data, and legal expenses.",
    ["c0053"], "Cyber", "definition"))

add(make(
    "Why do I need to sell cyber to a client who says they already follow data privacy laws?",
    "Compliance is actually one of the selling points rather than a reason to decline the coverage. Many jurisdictions "
    "have implemented data protection and privacy laws that impose strict obligations on businesses to safeguard "
    "customer data, and cyber liability insurance can help a business meet those compliance requirements and cover the "
    "costs associated with regulatory fines and penalties. Cyber threats are also becoming increasingly sophisticated "
    "and pervasive, posing a significant risk to businesses of all sizes and industries.",
    ["c0053"], "Cyber", "scenario"))

# ---------------------------------------------------------------- c0054 Cyber
add(make(
    "In the Equifax data breach, why was Equifax held liable if the attack came from outside?",
    "Although the attack was blamed on Chinese military hackers, Equifax was said to be liable for the damages because "
    "it failed to patch a basic vulnerability within its system despite having procedures in place to make sure such "
    "patches were applied promptly. Large amounts of data were reportedly extracted unnoticed because someone neglected "
    "to renew a security certificate. The breach resulted in one of the largest class action lawsuits in history, which "
    "Equifax eventually settled with those who suffered financial loss.",
    ["c0053", "c0054"], "Cyber", "scenario"))

add(make(
    "What was the WannaCry ransomware attack and how did it spread?",
    "WannaCry was a global cyber attack that targeted computers running the Microsoft Windows operating system, "
    "encrypting data and demanding ransom payments in Bitcoin. It affected hundreds of thousands of computers across "
    "roughly 150 countries. The ransomware cryptoworm was propagated using EternalBlue, a tool developed by the United "
    "States NSA that was stolen and leaked by a group called The Shadow Brokers a month before the attack.",
    ["c0054"], "Cyber", "definition"))

# ---------------------------------------------------------------- c0055 Cyber
add(make(
    "Why wasn't Microsoft held liable for WannaCry, and who was?",
    "Microsoft had already released a patch for the issue before the attack, so it was never held liable. The "
    "ransomware only affected organizations that did not update their Windows operating systems with the latest patches "
    "on a regular basis, and those companies ultimately faced the liability for not updating their operating systems.",
    ["c0055"], "Cyber", "scenario"))

add(make(
    "What do the Declarations and the Insuring Agreement each do in a cyber policy?",
    "The Declarations provide important details about the insured organization, such as its name, address, policy "
    "period, limits, and premium. The Insuring Agreement outlines the scope of coverage provided by the policy, "
    "including the specific perils and risks covered as well as any limitations or exclusions. Policy wording varies "
    "among carriers, but both sections are commonly found in a cyber policy.",
    ["c0055", "c0056"], "Cyber", "compare"))

# ---------------------------------------------------------------- c0056 Cyber
add(make(
    "Why are some words in the Insuring Agreement of a cyber policy in bold?",
    "Any bolded word written in the Insuring Agreement will have a definition in the policy's Definitions section. That "
    "section defines key terms and concepts used throughout the policy to ensure clarity and consistency in "
    "interpretation, so a bolded term is a signal to go read its defined meaning rather than assume the ordinary one.",
    ["c0056"], "Cyber", "definition"))

add(make(
    "What is the difference between the Conditions section and the Exclusions section of a cyber policy?",
    "Conditions specify the obligations and responsibilities of both the insured and the insurance carrier, including "
    "policy conditions, subrogation rights, notice requirements, and claims handling procedures. Exclusions outline the "
    "circumstances and risks that are not covered by the policy, and they need careful review to understand the limits "
    "of coverage. Endorsements are a separate component again: additional provisions or modifications that can be added "
    "to tailor the coverage to the insured's specific needs.",
    ["c0056"], "Cyber", "compare"))

add(make(
    "What counts as a cyber incident under a cyber policy?",
    "The policy's definition of Cyber Incident outlines what qualifies, and it may include unauthorized access or use "
    "of computer systems, data breaches, network disruptions, cyber extortion, or other specified cyber events. Because "
    "this is a defined term, the exact list governs what triggers the coverage sections of that particular form.",
    ["c0056", "c0057"], "Cyber", "definition"))

# ---------------------------------------------------------------- c0057 Cyber
add(make(
    "My client got hit through a security hole their IT team had flagged months earlier. Is that covered?",
    "It may not be. A cyber policy's Known Vulnerability Exclusion can exclude coverage for losses resulting from cyber "
    "incidents that exploit known security vulnerabilities, because insured organizations are expected to promptly "
    "address known vulnerabilities to minimize exposure. A related Known Circumstances Exclusion excludes claims "
    "arising from a cyber incident the insured was aware of, or had reason to believe could result in a claim, prior to "
    "the policy's effective date.",
    ["c0057"], "Cyber", "exclusion"))

add(make(
    "What does the war and terrorism exclusion take out of a cyber policy?",
    "It excludes coverage for losses or damages arising from war, acts of terrorism, or similar hostilities. It sits "
    "alongside the Intentional Acts Exclusion, which excludes losses resulting from intentional acts committed by the "
    "insured in order to prevent individuals from intentionally causing cyber incidents to claim insurance benefits.",
    ["c0057"], "Cyber", "exclusion"))

add(make(
    "What policy form is cyber liability usually written on?",
    "Cyber policies are primarily written on claims-made and reported (CMR) policy forms. Cyber Liability can be "
    "written on an Occurrence policy form in rare cases, but you should expect claims-made and reported, and handle the "
    "marketing and servicing of the account with the characteristics of a claims-made form in mind.",
    ["c0057"], "Cyber", "definition"))

# ---------------------------------------------------------------- c0058 Cyber
add(make(
    "What triggers coverage under a claims-made cyber policy?",
    "Coverage is triggered when a claim is made against the insured during the policy period. It does not matter when "
    "the alleged wrongful act occurred; what matters is when the claim is made. That is the defining difference from an "
    "occurrence form and it is why the retroactive date has to be tracked carefully.",
    ["c0058"], "Cyber", "definition"))

add(make(
    "What is a retroactive date and where do I find it?",
    "The retroactive date is the date shown on the declarations page, or on a special endorsement of the policy, that "
    "determines coverage and is the earliest date from which the insured is covered for claims arising from past acts. "
    "Claims arising from acts that occurred before the retroactive date are typically excluded from coverage.",
    ["c0058"], "Cyber", "definition"))

add(make(
    "What does tail coverage do on a cyber policy?",
    "Tail coverage is the Extended Reporting Period (ERP), a special endorsement that allows insureds to report claims "
    "even after the policy has expired or been cancelled. It provides additional time to report claims for acts that "
    "occurred during the policy period, which matters because the claims-made trigger otherwise depends on the claim "
    "being made while the policy is in force.",
    ["c0058"], "Cyber", "endorsement"))

# ---------------------------------------------------------------- c0059 Cyber
add(make(
    "What is the difference between first-party and third-party cyber coverage?",
    "First-party coverages protect the insured organization directly against its own losses resulting from a cyber "
    "incident, focusing on the insured's immediate financial and operational concerns. Third-party coverages protect "
    "the insured against claims made by third parties due to the insured's alleged negligence or failure to protect "
    "against cyber incidents, addressing the legal liabilities and financial consequences of those claims. A typical "
    "cyber policy includes an array of both.",
    ["c0058", "c0059"], "Cyber", "compare"))

add(make(
    "What does data breach response coverage pay for?",
    "It covers expenses related to responding to a data breach, including notification and credit monitoring costs, "
    "public relations, and crisis management. It is a first-party coverage, meaning it responds to the insured "
    "organization's own costs rather than to a claim brought by someone else.",
    ["c0059"], "Cyber", "definition"))

add(make(
    "A ransomware attack shut my client's systems down for a week and they had to rebuild their database. Which first-party coverages respond?",
    "Several first-party coverages are designed for exactly that sequence. Cyber Extortion Coverage provides for costs "
    "associated with extortion threats or ransom demands, including reimbursement of ransom payments where legally "
    "permissible. Business Interruption Coverage protects against income loss resulting from the incident and covers "
    "additional expenses incurred to restore operations. Data Restoration and Recovery Coverage covers the expenses of "
    "restoring or recreating lost or damaged data, including data recovery services and replication, and Cyber Forensic "
    "Investigation Coverage pays for the forensic work to determine the cause and extent of the incident.",
    ["c0059"], "Cyber", "scenario"))

# ---------------------------------------------------------------- c0060/c0061 Cyber
add(make(
    "What is privacy liability coverage on a cyber policy?",
    "Privacy Liability Coverage protects against claims arising from the unauthorized disclosure of personal "
    "information, including legal defense costs and settlements. It is a third-party coverage, so it responds to claims "
    "brought against the insured organization rather than to the organization's own breach response expenses.",
    ["c0060"], "Cyber", "definition"))

add(make(
    "A customer is suing my client saying their systems weren't secure enough. Which cyber coverage is that?",
    "That is Network Security Liability Coverage, a third-party coverage for claims alleging failure to protect against "
    "cyber attacks, including legal defense costs and settlements. Depending on how the claim is framed, Unauthorized "
    "Access Coverage may also apply, since it covers claims arising from unauthorized access to or use of computer "
    "systems, again including defense costs and settlements.",
    ["c0060", "c0061"], "Cyber", "scenario"))

add(make(
    "My client was accused of lifting a photo for their marketing posts. Does their cyber policy help?",
    "Media Liability Coverage on a cyber policy provides coverage for claims related to defamation, copyright "
    "infringement, or intellectual property violations in online content, advertisements, and social media activities, "
    "so a copyright allegation over online marketing content is the kind of claim it is written for. It is one of the "
    "third-party coverage sections of the policy.",
    ["c0061"], "Cyber", "scenario"))

add(make(
    "What kinds of third-party cyber costs does the policy end up paying?",
    "Third-party claim costs fall into legal defense costs, settlements and damages, and regulatory fines and "
    "penalties. Legal defense encompasses hiring legal counsel, conducting investigations, collecting evidence, and "
    "representing the business throughout the proceedings. Settlements and damages are what is paid to the claimants if "
    "the business is found liable or settles. Regulatory fines and penalties may be imposed where the business is found "
    "to have violated applicable data protection and privacy regulations, and vary greatly by jurisdiction and severity "
    "of the violation.",
    ["c0061", "c0062"], "Cyber", "definition"))

# ---------------------------------------------------------------- c0062 Cyber
add(make(
    "Are the cybercrime coverages automatically included when I quote a cyber policy?",
    "Usually not. Because of their high risk and frequency, it is common for the cybercrime coverages to have to be "
    "added manually when quoting, and they may carry lower limits and higher deductibles than the rest of the coverages "
    "shown on the policy. These are the most common coverages for claims, so leaving them off the quote is a real gap.",
    ["c0062"], "Cyber", "workflow"))

add(make(
    "What is social engineering fraud coverage?",
    "Social Engineering Fraud Coverage, also known as phishing coverage, protects businesses from fraudulent schemes "
    "that exploit human vulnerabilities rather than technical ones. It typically covers losses incurred due to "
    "deception, trickery, or manipulation where individuals are convinced to transfer money, provide sensitive "
    "information, or perform unauthorized actions based on a fraudulent communication.",
    ["c0062"], "Cyber", "definition"))

add(make(
    "A hacker got into my client's email and wired money out of their account. Is that social engineering or funds transfer fraud?",
    "That is Funds Transfer Fraud Coverage, which provides protection for financial losses resulting from unauthorized "
    "electronic funds transfers initiated by a cybercriminal who gains unauthorized access to a business's computer "
    "system or email accounts and fraudulently directs funds to their own account or another fraudulent destination. "
    "Social Engineering Fraud is the different scenario where a person at the business is deceived or manipulated into "
    "making the transfer themselves.",
    ["c0062"], "Cyber", "compare"))

# ---------------------------------------------------------------- c0063 Cyber
add(make(
    "What does computer fraud coverage address?",
    "Computer Fraud Coverage addresses financial losses resulting from unauthorized access to a computer system with "
    "the intent to commit fraud. It typically includes losses arising from the fraudulent input, deletion, or "
    "alteration of electronic data or programs within the insured's computer system.",
    ["c0063"], "Cyber", "definition"))

add(make(
    "How are the limits laid out on a cyber liability policy?",
    "The limits show a separate limit for each of the coverage categories, along with a Policy Aggregate. Those limits "
    "vary and can be as low as $25,000 up to $1,000,000, depending on the industry, risk, and carrier policy form. "
    "Sublimits are common for some coverages and will be lower than the limits shown for the rest of the policy.",
    ["c0063"], "Cyber", "numeric"))

add(make(
    "Which cyber coverages usually carry a sublimit?",
    "The coverages that often carry a lower sublimit are the cybercrime coverages, crisis management expenses, "
    "electronic data restoration, identity theft, and regulatory proceedings, penalties and fines. A sublimit is less "
    "than the limits shown for the other coverages on the policy, so these need to be read separately from the headline "
    "limit when comparing quotes.",
    ["c0063"], "Cyber", "numeric"))

add(make(
    "Can other management liability coverages be added onto a cyber policy?",
    "Yes. Cyber Liability can be written stand-alone, or it can contain endorsement options that package other common "
    "management liability coverages. Those include Fiduciary Liability, which extends coverage to claims arising from "
    "breaches of fiduciary duties such as mismanagement of employee benefit plans, and Employment Practices Liability "
    "(EPL), which covers employment-related claims including wrongful termination, discrimination, harassment, and "
    "retaliation.",
    ["c0063"], "Cyber", "endorsement"))

# ---------------------------------------------------------------- c0064 Cyber
add(make(
    "What does adding Crime or Kidnap and Extortion coverage to a cyber policy give the client?",
    "Crime Coverage added to a cyber policy protects against financial losses resulting from crimes such as theft, "
    "embezzlement, fraud, or forgery committed by employees or third parties, giving an extra layer of protection "
    "against internal dishonesty or fraudulent acts that may impact the company's financial standing. Kidnap and "
    "Extortion (K&R) Coverage safeguards individuals and companies against the risks of kidnapping, extortion, or "
    "hijacking, and including it with cyber can help mitigate potential threats to directors and officers by providing "
    "financial support and professional assistance in managing crisis situations. A Directors & Officers Liability "
    "endorsement is also available to address D&O liability arising from cybersecurity breaches or data privacy "
    "violations.",
    ["c0063", "c0064"], "Cyber", "endorsement"))

add(make(
    "My client wants to just add cyber onto their BOP to save money. What should I tell them?",
    "The premium savings are generally not worth the limited coverage provided and the additional risk the insured "
    "takes on. Limits on a BOP can be capped at as little as $25,000 to $50,000, which can be inadequate against the "
    "average costs of a cyber incident, and the coverages available are limited, generally including only one or two of "
    "the coverages found on a full cyber policy. All of these factors should be considered and discussed with the "
    "client before quoting or binding coverage.",
    ["c0064"], "Cyber", "scenario"))

add(make(
    "If cyber is packaged on a BOP, does the client still get social engineering and funds transfer fraud coverage?",
    "Almost never. The cybercrime coverages, meaning Social Engineering, Computer Fraud, and Funds Transfer Fraud, are "
    "almost never covered when cyber is included with a BOP, and generally are not even available to be added there. "
    "That matters because those are among the most common sources of cyber claims.",
    ["c0064"], "Cyber", "exclusion"))

# ---------------------------------------------------------------- c0065 Cyber
add(make(
    "What is the difference between a deductible and a self-insured retention on a cyber policy?",
    "Both are mechanisms that make the insured responsible for a portion of the payments on each claim, but they work "
    "differently. With a deductible, the carrier will normally begin defending the claim right away and then bill the "
    "insured separately as the claim progresses to recoup the deductible, which helps prevent delays in the claim "
    "resolution process. With a Self-Insured Retention (SIR), the insured is required to pay all expenses out of pocket "
    "immediately until the SIR amount is satisfied before the carrier will pay any expense.",
    ["c0065"], "Cyber", "compare"))

add(make(
    "What deductible or SIR amounts are typical on a cyber policy?",
    "Typical deductible or SIR limits cover a very broad range, anywhere from $5,000 to $25,000, depending on the "
    "industry, claim history, and the policy limits provided. Both are devices for making the insured responsible for a "
    "share of each claim, so the amount should be read together with which of the two mechanisms the quote uses.",
    ["c0065"], "Cyber", "numeric"))

add(make(
    "What drives the premium on a cyber liability policy?",
    "Business size and industry is a primary factor: larger organizations, and those in high-risk industries such as "
    "healthcare or financial services, generally have higher premiums because of their increased exposure to cyber "
    "risks. Annual revenue is also often a factor, since higher revenue typically indicates a larger customer base and "
    "more valuable data and therefore an increased risk profile. The insured's data and network security measures are "
    "the third factor.",
    ["c0065", "c0066"], "Cyber", "definition"))

# ---------------------------------------------------------------- c0066 Cyber
add(make(
    "What happens if a cyber applicant has no cybersecurity measures in place at all?",
    "Carriers require the insured organization to have data security practices in place, including cybersecurity "
    "measures, encryption, firewalls, intrusion detection systems, and employee training. Stronger security measures "
    "can potentially lead to lower premiums, while not having them at all will almost always result in declination of "
    "coverage.",
    ["c0066"], "Cyber", "scenario"))

add(make(
    "What does the account management part of the cyber training actually cover?",
    "Part 2 covers the account management and special servicing requirements for cyber liability policies: underwriting "
    "requirements, application requirements, marketing submissions to carriers, working with wholesalers, binding "
    "coverage, policy administration, certificates of insurance, claim reporting, and final audits. Part 1 by contrast "
    "covers the policy form, the available coverages, and the primary rating factors affecting premium.",
    ["c0066"], "Cyber", "workflow"))

# ---------------------------------------------------------------- c0067 Cyber
add(make(
    "What is the primary rating exposure on a cyber submission?",
    "Estimated sales or revenue is the primary rating exposure used to determine the premium, and changes to that "
    "figure each year will result in changes to the premium. Alongside it, submissions typically require business "
    "details such as the legal name, mailing address, physical location address if different, phone number, email "
    "address, and the date the business was established, plus the business type and industry.",
    ["c0067"], "Cyber", "numeric"))

add(make(
    "What does an underwriter mean by cyber risk exposure on the application?",
    "Cyber risk exposure refers to the factors the underwriter considers about the client's digital footprint, which "
    "may include the type and volume of data collected and stored, online transaction volume, use of cloud services, "
    "and the organization's online presence. It is collected alongside the business details and the retroactive date "
    "where prior claims-made coverage is in place.",
    ["c0067"], "Cyber", "definition"))

add(make(
    "Besides security tools, what risk management information do cyber underwriters ask for?",
    "Insurers may ask about the organization's risk management practices, such as regular cybersecurity assessments, "
    "incident response plans, employee training, and data backup strategies. They also weigh claims history heavily, "
    "since a record of past claims or significant breaches can result in higher premiums because of the perceived "
    "higher risk.",
    ["c0067"], "Cyber", "workflow"))

# ---------------------------------------------------------------- c0068 Cyber
add(make(
    "Is there an ACORD cyber application form?",
    "Cyber ACORD application forms are not typically used when creating a submission. Instead, most carriers will "
    "require a general ACORD 125 form along with a supplemental application completed for submission purposes, unless "
    "the carrier has the ability to quote online.",
    ["c0068"], "Cyber", "form"))

add(make(
    "What do I send when a cyber submission has to go to the underwriter by email?",
    "Many direct standard carriers can quote cyber online, but some still require the submission to be emailed directly "
    "to a technology underwriter. If you are emailing, send the ACORD 125 application, the carrier supplement, and five "
    "years of loss runs if available.",
    ["c0068"], "Cyber", "workflow"))

add(make(
    "Which cyber accounts can't be placed with a standard carrier?",
    "Cyber Liability can be placed with most standard carriers, but some industries cannot be quoted there, such as "
    "insurance agencies, healthcare facilities, and others with high exposure to large amounts of sensitive personal "
    "data. In those cases you submit to a wholesaler who can access both admitted and non-admitted carriers with more "
    "flexible underwriting guidelines.",
    ["c0068"], "Cyber", "scenario"))

# ---------------------------------------------------------------- c0069 Cyber
add(make(
    "How many declinations before I take a cyber account to a wholesaler?",
    "The general rule of thumb is three declinations from your standard or direct carriers. Your agency will likely be "
    "appointed with one or more wholesalers, and you should confer with another member of the agency on which "
    "wholesaler may be the best fit to start with.",
    ["c0068", "c0069"], "Cyber", "workflow"))

add(make(
    "I have three cyber quotes in front of me. What do I compare besides price?",
    "Compare coverage limits to make sure all the quotes offer the same coverages and limits, noting any differences. "
    "Note the deductible amounts and which are SIR options rather than true deductibles, since a deductible option is "
    "generally preferred over an SIR. Check that the quotes pick up the same retroactive date as the expiring policy to "
    "avoid gaps, and where retroactive dates do not apply, look for prior acts wording so incidents before policy "
    "inception are covered. Finally confirm whether each quote is on an occurrence or claims-made form.",
    ["c0069"], "Cyber", "workflow"))

add(make(
    "What should I do with the list of endorsements shown on a cyber quote?",
    "A scheduled list of endorsements should be provided on the quote. Read over the list and ask to see copies of any "
    "exclusion endorsement forms that you do not recognize, or that sound like they may be excluding parts or all of "
    "the insured's business operations. Reviewing that list is part of comparing quotes, not an optional step.",
    ["c0069"], "Cyber", "exclusion"))

# ---------------------------------------------------------------- c0070 Cyber
add(make(
    "Where does cyber liability go on a certificate of insurance?",
    "Cyber Liability is always issued on the ACORD 25 form, and because it is a specialty coverage, it is manually "
    "typed into the empty space left open under the Umbrella section of the certificate. It is not common for cyber to "
    "be requested or shown on a certificate at all, other than the initial Proof of Insurance issued to the client when "
    "coverage is bound.",
    ["c0069", "c0070"], "Cyber", "form"))

add(make(
    "Walk me through typing a cyber certificate manually.",
    "Enter the named insured and the location address, which is not the mailing address and should evidence the "
    "location to which coverage applies. For the insurer information, make sure you use the underwriting company rather "
    "than the parent name of the carrier, and match the NAIC number to that underwriting company. Manually type in the "
    "insurer letter in the upper right-hand corner that matches the carrier underwriting company, type the line of "
    "business Cyber Liability into the blank field below the other coverages listed, then the policy number and the "
    "effective and expiration dates, and the per claim and aggregate limits for all coverages. Finish with the "
    "certificate holder name and address and the electronic signature of the licensed producer.",
    ["c0070"], "Cyber", "workflow"))

add(make(
    "Should a client report a suspected cyber incident even if nobody has sued them yet?",
    "Yes, as best practice clients are encouraged to put the carrier on notice for any potential incident they feel may "
    "give rise to a formal written claim in the future. This gives the carrier time to provide interventions that could "
    "lessen the severity, or to perform a thorough investigation while the details are fresh. Claims reporting itself "
    "is typically handled by the agent directly to the carrier after receiving notice of a claim from the client.",
    ["c0070"], "Cyber", "workflow"))

add(make(
    "Are cyber liability policies audited at expiration?",
    "Cyber Liability policies are not generally audited after policy expiration, and no further special servicing "
    "should be required once the term ends.",
    ["c0070"], "Cyber", "workflow"))

# ---------------------------------------------------------------- c0071 D&O
add(make(
    "What is Directors and Officers liability insurance?",
    "Directors and Officers Liability (D&O), often referred to as Management Liability, is a type of insurance policy "
    "that provides coverage for legal claims made against a company's directors and officers. Those individuals can "
    "include board members, executives, and other high-ranking officials who make important decisions on behalf of the "
    "organization, and they can also include former and future directors and officers of the company.",
    ["c0071"], "D&O", "definition"))

add(make(
    "Who counts as a director for D&O purposes?",
    "Directors are individuals appointed or elected to a company's board of directors, responsible for overseeing the "
    "overall management and strategic direction of the organization. They are expected to make informed decisions, "
    "exercise due care, and act in good faith, and they play a crucial role in setting company policies, approving "
    "major transactions, appointing key executives, and ensuring compliance with legal and regulatory requirements.",
    ["c0071"], "D&O", "definition"))

add(make(
    "What is the difference between a director and an officer on a D&O policy?",
    "Directors are appointed or elected to the board and oversee the overall management and strategic direction of the "
    "organization, setting company policies, approving major transactions and appointing key executives. Officers are "
    "appointed by the board of directors to manage day-to-day operations and hold specific positions such as Chief "
    "Executive Officer (CEO), Chief Financial Officer (CFO), and Chief Operating Officer (COO). Officers implement the "
    "strategic vision set by the board, oversee functional areas, make operational decisions, manage employees, and "
    "ensure the company's financial health and growth.",
    ["c0071", "c0072"], "D&O", "compare"))

# ---------------------------------------------------------------- c0072 D&O
add(make(
    "What fiduciary duties do directors and officers owe?",
    "They owe the company and its shareholders the duty of care, the duty of loyalty, and the duty of obedience. The "
    "duty of care requires them to exercise reasonable care, skill, and diligence, making informed decisions based on "
    "all available information and acting as a prudent person would in similar circumstances. The duty of loyalty "
    "requires them to act in the best interests of the company, avoid conflicts of interest, disclose potential "
    "conflicts and recuse themselves where they have a personal interest. The duty of obedience requires them to act "
    "within the company's governing documents, such as the articles of incorporation and bylaws, and to comply with "
    "applicable laws and regulations.",
    ["c0072"], "D&O", "definition"))

add(make(
    "A board member pushed through a deal that also benefited a company he owns. Which duty is that?",
    "That implicates the duty of loyalty, which requires directors and officers to act in the best interests of the "
    "company, avoiding conflicts of interest and prioritizing the company's well-being over personal gain. They are "
    "expected to disclose any potential conflicts and recuse themselves from decisions where they have a personal "
    "interest. Failure to fulfill these duties, or engaging in wrongful acts, can lead to legal claims against "
    "directors and officers and expose them to personal liability.",
    ["c0072"], "D&O", "scenario"))

# ---------------------------------------------------------------- c0073 D&O
add(make(
    "Why does a privately held company need D&O coverage?",
    "Directors and officers make important decisions that impact the organization's growth, strategy, and financial "
    "well-being, which exposes them to various risks and liabilities. D&O coverage acts as a shield, protecting them "
    "from personal liability for decisions and actions taken on behalf of the company and providing financial "
    "protection if they are personally sued or face allegations of wrongdoing. It also contributes to safeguarding the "
    "company's reputation, encouraging sound decision-making, attracting investors and business partners, and helping "
    "the company stay within legal and regulatory compliance.",
    ["c0073"], "D&O", "scenario"))

add(make(
    "What is the severability provision in a D&O policy?",
    "Severability ensures that the wrongful acts or knowledge of one insured person do not automatically taint the "
    "coverage for other insured persons. It protects innocent insureds from being penalized for the actions of a few, "
    "which matters when one executive's conduct is the subject of the claim.",
    ["c0073"], "D&O", "definition"))

add(make(
    "Are defense costs inside or outside the limit on a D&O policy?",
    "It depends on the policy. Defense costs, which are generally incurred in responding to claims or lawsuits, can be "
    "included within the policy limit, or they can be provided in addition to the limit, which is known as outside the "
    "limit coverage. That distinction should be confirmed on the form, because defense costs inside the limit erode "
    "what is left to pay a settlement.",
    ["c0073"], "D&O", "compare"))

# ---------------------------------------------------------------- c0074 D&O
add(make(
    "Does a D&O policy cover the company itself or only the individuals?",
    "Many D&O policies offer entity coverage, which covers claims brought directly against the company itself and "
    "protects the organization from lawsuits or regulatory actions separate from claims against individual directors "
    "and officers. The policy also defines who is considered an insured person, which can include directors, officers, "
    "employees, and certain volunteers or committee members.",
    ["c0073", "c0074"], "D&O", "definition"))

add(make(
    "What does the insured vs insured exclusion do?",
    "Some D&O policies contain an insured vs. insured exclusion, meaning the coverage may not apply when one person "
    "within the organization sues another person within the same organization. It exists to prevent situations where "
    "individuals within the company might collude or make fraudulent claims against each other just to benefit from the "
    "insurance coverage.",
    ["c0074"], "D&O", "exclusion"))

add(make(
    "My client's directors are being sued over advice they gave a customer. Will D&O respond?",
    "Possibly not. D&O policies may exclude claims related to professional services provided by insured individuals, "
    "because those risks are typically covered by professional liability or errors and omissions insurance instead. "
    "Other common D&O exclusions to check are prior and pending litigation, which excludes claims arising from facts or "
    "circumstances known or pending prior to the policy's inception date, and fraudulent acts, which excludes claims "
    "related to fraudulent, criminal, or deliberately dishonest acts committed by insured individuals.",
    ["c0074"], "D&O", "exclusion"))

add(make(
    "What policy form is D&O written on?",
    "D&O policies are primarily written on claims-made and reported (CMR) policy forms. Directors & Officers Liability "
    "can be written on an occurrence policy form in rare cases, but you should expect the claims-made and reported form "
    "and handle marketing and servicing with the characteristics of a claims-made form in mind.",
    ["c0074"], "D&O", "definition"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

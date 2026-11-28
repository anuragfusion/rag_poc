"""Wave 06: General Liability, Part 1 Coverage Fundamentals (c0125-c0149)."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make  # noqa: E402

WAVE = "06"
GL = "General Liability"
R = []
add = R.append

# ----------------------------------------------------------------- c0125
add(make(
    "What is General Liability insurance?",
    "General Liability Insurance is a type of coverage that protects businesses "
    "from financial losses resulting from third-party claims for bodily injury, "
    "property damage, or personal and advertising injury. It acts as a safeguard "
    "against liabilities arising out of everyday operations, premises, products "
    "or completed work.",
    ["c0125"], GL, "definition"))

add(make(
    "What is the purpose of carrying a General Liability policy?",
    "It serves a dual purpose: providing financial protection for the business "
    "and mitigating the legal and financial risks that come with third-party "
    "claims. For the business, it covers bodily injury, property damage, and "
    "personal and advertising injury claims brought by third parties, which "
    "protects business assets from costly legal actions and the financial losses "
    "those claims can cause.",
    ["c0125"], GL, "definition"))

add(make(
    "Which exposures does General Liability respond to besides the premises "
    "themselves?",
    "Beyond the premises, General Liability protects against liabilities arising "
    "from the business's everyday operations, its products, and its completed "
    "work. The claims it responds to are third-party claims for bodily injury, "
    "property damage, or personal and advertising injury.",
    ["c0125"], GL, "definition"))

# ----------------------------------------------------------------- c0126
add(make(
    "How does General Liability protect the third party, not just the business?",
    "It ensures that third parties such as customers, clients or members of the "
    "public are financially protected if they suffer bodily injury, property "
    "damage, or personal and advertising injury as a result of the business's "
    "operations. It gives them a means to seek compensation for their losses and "
    "expenses resulting from the incident.",
    ["c0126"], GL, "definition"))

add(make(
    "A customer trips over a loose wire in my client's electronics store and is "
    "injured. What does the GL policy do?",
    "General Liability would respond. It would cover the customer's medical "
    "expenses related to the injuries caused by the fall, and if the customer "
    "then sues the business for negligence, the policy would also cover legal "
    "defense costs and any resulting settlement or judgment amounts.",
    ["c0126"], GL, "scenario"))

# ----------------------------------------------------------------- c0126/c0127
add(make(
    "A home builder finishes a custom house and the homeowners later find the "
    "foundation was built improperly, cracking the walls. Which coverage "
    "responds?",
    "This is a products or completed operations liability claim, so "
    "Products/Completed Operations Liability coverage would respond to protect "
    "the construction company. It would cover the costs of the necessary repairs "
    "to the foundation and any additional damages caused by the defect, and it "
    "may also cover legal defense costs if the homeowners pursue a lawsuit.",
    ["c0126", "c0127"], GL, "scenario"))

# ----------------------------------------------------------------- c0127
add(make(
    "Is a business legally required to buy General Liability insurance?",
    "In many jurisdictions businesses are not legally mandated to carry General "
    "Liability Insurance, although the specific legal requirements can vary by "
    "jurisdiction. However, certain industries, contracts or lease agreements may "
    "require a business to have General Liability Insurance as a condition of "
    "participation or compliance, so businesses need to understand the "
    "regulations in their own country and state.",
    ["c0127"], GL, "definition"))

add(make(
    "Does General Liability have to be a stand-alone policy?",
    "No. General Liability can be written as a stand-alone policy or combined "
    "with other coverages such as Property under a Package policy, which may also "
    "be referred to as a Business Owners Policy or BOP. Either way the policy "
    "structure consists of several key components that work together to provide "
    "financial protection to the insured business.",
    ["c0127"], GL, "compare"))

# ----------------------------------------------------------------- c0128
add(make(
    "What are the main sections that make up a General Liability policy?",
    "A General Liability policy is typically built from the Declarations, the "
    "Schedule of Classifications, the Scheduled List of Endorsements, the "
    "Insuring Agreement with its Conditions and Exclusions, and the Endorsements "
    "themselves. These components work together to provide the financial "
    "protection the insured business is buying.",
    ["c0128"], GL, "form"))

add(make(
    "What information should I expect to find on the declarations page of a GL "
    "policy?",
    "The Declarations section sits at the beginning of the policy and gives "
    "information about the carrier, the insured and the policy coverage details. "
    "It is commonly several pages long and is considered the most informative and "
    "important section of the policy, showing carrier information, the policy "
    "number, insured information such as the named insured and mailing address, "
    "agent information, policy term dates, limits and deductible information, "
    "premium, the location schedule, and the retroactive date, which only applies "
    "to claims-made policies.",
    ["c0128"], GL, "form"))

add(make(
    "What is the Schedule of Classifications page for?",
    "It is the section of a General Liability policy that identifies and "
    "categorizes the various operations or business activities the insured "
    "conducts, giving a detailed breakdown of the classifications or codes "
    "assigned to those operations. Those classifications help determine the "
    "premium calculation, and the page also shows how premium is determined by "
    "displaying the Rating Basis and Exposure.",
    ["c0128"], GL, "form"))

add(make(
    "Where do I look to find whether a particular endorsement form is on the "
    "policy?",
    "Check the Scheduled List of Endorsements, which is considered part of the "
    "Declarations section. It outlines any modifications, additions or exclusions "
    "to the standard policy terms and conditions, which makes it the reference "
    "point when you are searching for a specific endorsement form added to the "
    "policy either for coverage or as an exclusion.",
    ["c0128"], GL, "workflow"))

# ----------------------------------------------------------------- c0129
add(make(
    "What does the Insuring Agreement do in a General Liability policy?",
    "The Insuring Agreement identifies the policy form type and outlines the core "
    "coverage the carrier provides. It is broken down into sections covering "
    "definitions of policy terms, what coverage the carrier agrees to pay for in "
    "exchange for the premium, and the conditions setting out the duties and "
    "responsibilities of both the carrier and the insured.",
    ["c0129"], GL, "definition"))

add(make(
    "Are all carriers' GL policies basically the same wording?",
    "No. While many people believe all policies are the same, each carrier's "
    "Insuring Agreement varies in its wording on Coverage, Definitions, "
    "Conditions and Exclusions. For General Liability in particular, pay close "
    "attention to the definitions of a claim, notice of claim, and the policy "
    "form.",
    ["c0129"], GL, "compare"))

add(make(
    "What are the most common exclusions on a General Liability policy?",
    "After each section of the Insuring Agreement the policy sets out Exclusions "
    "making clear what the carrier will not cover. The most common are expected "
    "or intended injury, contractual liability, liquor liability, employer's "
    "liability, pollution, war, aircraft, auto or watercraft, mobile equipment, "
    "and breach of contract.",
    ["c0129"], GL, "exclusion"))

add(make(
    "What is an endorsement and where is it attached in the policy?",
    "Endorsements are modifications or additions to the standard policy terms and "
    "conditions, and they can change coverage limits, extend or restrict "
    "coverage, or introduce special provisions. They are commonly attached at the "
    "end of the policy, after the Insuring Agreement, Definitions and Conditions "
    "sections. To see them all at a glance, refer instead to the Schedule of "
    "Forms in the Declarations section.",
    ["c0129"], GL, "endorsement"))

# ----------------------------------------------------------------- c0130
add(make(
    "What is the difference between an occurrence form and a claims-made form?",
    "An Occurrence policy form covers claims arising from incidents that occur "
    "during the policy period, regardless of when the claim is filed. A "
    "Claims-made policy form covers claims that are made and reported to the "
    "insurance company during the policy period, within a Retroactive Coverage "
    "Date, or within the Extended Reporting Period. Knowing which form applies "
    "matters for proper servicing, such as issuing certificates of insurance, and "
    "for claim reporting.",
    ["c0130"], GL, "compare"))

add(make(
    "A customer slipped and fell in my client's store in 2022 but only filed the "
    "claim in 2023. Which policy pays if they are on an occurrence form?",
    "The Occurrence policy that was in effect in 2022 would be triggered to cover "
    "the claim. An occurrence form covers claims arising from incidents that "
    "occur during the policy period regardless of when the claim is actually "
    "filed, so the year of the incident, not the year of the filing, determines "
    "which policy responds.",
    ["c0130"], GL, "scenario"))

# ----------------------------------------------------------------- c0131
add(make(
    "How can I tell from the policy itself that I am looking at a claims-made "
    "reported form?",
    "You can identify a claims-made reported policy form by reviewing the first "
    "page of the Insuring Agreement. Claims-made policies come in two variations, "
    "Claims-Made Reported and Claims-Made Incident Sensitive, and the primary "
    "difference between them is the trigger for coverage, so confirming which one "
    "you have in the Insuring Agreement matters before you advise on reporting.",
    ["c0131"], GL, "workflow"))

add(make(
    "Under a CMIS form, does the claim itself have to be reported before the "
    "policy expires?",
    "No. Claims-Made Incident Sensitive (CMIS) policies require only that the "
    "incident occur and be reported to the carrier during the policy period, even "
    "if the claim is not reported until after the policy expires. This matters "
    "because an incident causing injury can take months to a year to turn into a "
    "lawsuit, and it is likely the claim will not be submitted until after policy "
    "expiration.",
    ["c0131"], GL, "definition"))

# ----------------------------------------------------------------- c0132
add(make(
    "A customer slipped in July 2022 on a 2022-2023 CMIS policy, the business "
    "reported the incident right away, and the lawsuit was only filed in February "
    "2023 after the policy expired. Who covers it?",
    "The carrier on the 2022-2023 policy year responds, because the business "
    "reported the incident during the policy period. Under a Claims-Made Incident "
    "Sensitive form only the incident has to occur and be reported within the "
    "policy period, so when the lawsuit is filed in February 2023 the business "
    "reports the claim back against the incident reported in July 2022 and that "
    "carrier provides coverage even though the policy has expired.",
    ["c0132"], GL, "scenario"))

add(make(
    "Which part of the policy tells me whether a form is Claims-Made Incident "
    "Sensitive?",
    "Review the Definition of a Claim, or the Notice of Claim sections in the "
    "Insuring Agreement. That is where the incident-sensitive trigger shows up, "
    "and a sample page is attached in the training materials for comparison.",
    ["c0132"], GL, "workflow"))

add(make(
    "What is a Retroactive Coverage date on a claims-made policy?",
    "With claims-made policies coverage is typically limited to claims reported "
    "during the policy term, but the retroactive coverage date means that even if "
    "a claim is not reported within the policy term, a new carrier may still pick "
    "up coverage going all the way back to that retroactive date. For example, if "
    "a claims-made form was purchased on 10/27/2020 and the current policy period "
    "is 10/27/2022 to 10/27/2023 with a Retroactive Coverage Date of 10/27/2020, "
    "the carrier would potentially cover any incident that has since developed "
    "into a claim going back to 10/27/2020.",
    ["c0132"], GL, "definition"))

# ----------------------------------------------------------------- c0133
add(make(
    "What date should the retroactive date be set to, and how long should it be "
    "carried?",
    "The starting date for retroactive coverage should be the first day the "
    "claims-made policy was put in force. It should be carried until the policy "
    "is either no longer written on a claims-made form, or there is no further "
    "need for continued coverage because the insured is no longer in business.",
    ["c0133"], GL, "workflow"))

add(make(
    "If a claims-made policy is not renewed or is moved to an occurrence form, "
    "how long does the insured have to report claims?",
    "Most claims-made policies include an automatic 30 to 90 days after policy "
    "expiration to report any claims or incidents that occurred within the policy "
    "period but have not yet been reported. Because some claims take months or "
    "even years to develop into formal litigation, the carrier also offers the "
    "insured the option to purchase an Extended Reporting Period (ERP), known as "
    "“Tail” coverage, for additional reporting time.",
    ["c0133"], GL, "numeric"))

add(make(
    "Does buying tail coverage extend the policy so new incidents are covered?",
    "No. An Extended Reporting Period (ERP), or Tail coverage, is an optional "
    "endorsement to a claims-made policy that gives the policyholder additional "
    "time to report claims that occurred during the policy period but were not "
    "reported until after expiration. It does not extend policy coverage, so if "
    "an incident or claim occurs after policy expiration the carrier is not "
    "picking up that exposure.",
    ["c0133"], GL, "endorsement"))

# ----------------------------------------------------------------- c0134
add(make(
    "How long is tail coverage usually purchased for and what does it cost?",
    "The typical time period to purchase an ERP or “Tail” policy is 1 to "
    "2 years, depending on the industry, and it is generally 100% to 150% of the "
    "original policy premium.",
    ["c0134"], GL, "numeric"))

add(make(
    "What are the different coverage sections inside a General Liability policy?",
    "General Liability policies break down into seven coverage sections: premises "
    "liability, products liability, completed operations liability, advertising "
    "injury, personal injury, damage to rented premises, and property damage. "
    "Premises liability responds when a customer slips and falls in the store, "
    "products liability when something the business sells is defective and harms "
    "a consumer, completed operations when a contractor's finished work later "
    "fails or causes damage, and advertising injury when the business's "
    "advertising harms a competitor's reputation or infringes their intellectual "
    "property.",
    ["c0134"], GL, "definition"))

add(make(
    "My client is accused of slander in a social media post about a competitor. "
    "Which GL coverage section is that?",
    "That falls under Personal injury coverage, which responds when a business or "
    "its employees are accused of slander, libel, or false imprisonment, leading "
    "to a claim for damages. It is distinct from Advertising injury, which is "
    "where the business's advertising harms a competitor's reputation or "
    "infringes on their intellectual property.",
    ["c0134"], GL, "scenario"))

add(make(
    "What is Employee Benefits Liability coverage?",
    "Employee Benefits Liability (EBL) provides protection against liability "
    "arising from errors made to employee benefits, such as health insurance or "
    "401k benefits, upon enrollment, during or after employment. It includes "
    "claims related to wrongful denial of benefits, failure to enroll eligible "
    "employees, or improper advice or communication regarding benefits.",
    ["c0134"], GL, "definition"))

# ----------------------------------------------------------------- c0135
add(make(
    "Is Employee Benefits Liability part of the General Liability coverage?",
    "No, EBL is not considered General Liability coverage, although it is "
    "typically added onto the General Liability policy and should be purchased by "
    "any business that offers benefits or healthcare to employees. It will always "
    "carry a separate policy limit and aggregate and a separate deductible, and "
    "it will almost always be written on a claims-made policy form even when the "
    "General Liability itself is on an occurrence form.",
    ["c0135"], GL, "compare"))

add(make(
    "What limits would I typically see on a General Liability policy?",
    "A typical General Liability schedule of limits shows $2,000,000 General "
    "Aggregate, $2,000,000 Products/Completed Operations, $1,000,000 Per "
    "Occurrence, $1,000,000 Personal Injury/Advertising, $50,000 Damage to Rented "
    "Premises and $5,000 Medical Payments, with Employee Benefits Liability at "
    "$1,000,000 per claim and $1,000,000 aggregate. Limits can vary and should be "
    "reviewed against the insured's contract needs or exposure, especially for "
    "construction or larger companies.",
    ["c0135"], GL, "numeric"))

add(make(
    "A contract requires higher limits than my client's GL policy carries. What "
    "are the options?",
    "Limits should always be reviewed against the insured's contract needs or "
    "exposure, particularly for construction or larger companies. If higher "
    "limits are required, the carrier may be able to increase the limits on the "
    "policy, or an Umbrella/Excess policy can be purchased to provide the "
    "additional coverage.",
    ["c0135"], GL, "workflow"))

add(make(
    "What does the limit shown next to each coverage type actually mean?",
    "It is the maximum the carrier will pay for that particular coverage per "
    "claim. That matters most for coverages like Medical Expenses and Fire "
    "Damage, which typically carry limits of $5,000 for Medical Expenses and "
    "$50,000 for Fire Damage, meaning the carrier caps payment at those amounts "
    "for each claim under that coverage.",
    ["c0135"], GL, "numeric"))

# ----------------------------------------------------------------- c0136
add(make(
    "If my client has several claims in one year, when does the carrier stop "
    "paying?",
    "The insured can have multiple claims across the various coverages and the "
    "carrier will continue to pay new claims until the General Aggregate limit "
    "for the policy term is reached. Each individual coverage is still capped at "
    "its own per-claim limit, but the General Aggregate is the total the carrier "
    "will pay for claims in one policy term.",
    ["c0136"], GL, "scenario"))

add(make(
    "What is the General Aggregate and what are the three ways it can apply?",
    "The General Aggregate is the total limit amount a carrier will pay for "
    "claims in one policy term, and on a General Liability policy it can respond "
    "either Per Policy, Per Location, or Per Project. Understanding which applies "
    "matters both for coverage purposes and for issuing certificates of insurance "
    "correctly.",
    ["c0136"], GL, "definition"))

add(make(
    "When would a risk need a Per Location aggregate instead of a Per Policy "
    "aggregate?",
    "Per Policy Aggregate is the most traditional and works like other policies, "
    "where the limit shown is the maximum the carrier pays for all claims "
    "occurring during the policy dates on the declarations page. Per Location "
    "Aggregate is used for risks with multiple locations or locations with "
    "high-risk profiles, and makes a General Aggregate apply separately to each "
    "location rather than one aggregate shared across all locations for the term.",
    ["c0136"], GL, "compare"))

add(make(
    "Why is a Per Project aggregate more expensive?",
    "A Per Project Aggregate is used for contractor risks taking on high-value or "
    "long-term projects, and means the General Aggregate applies to each project "
    "instead of one aggregate being shared across all projects on the policy. "
    "With both Per Location and Per Project aggregates you can expect premiums to "
    "be much higher, because the carrier is significantly increasing the limits "
    "available to cover claims.",
    ["c0136"], GL, "compare"))

# ----------------------------------------------------------------- c0137
add(make(
    "Do General Liability policies carry deductibles?",
    "They can. GL policies can have deductibles that apply to liability claims, "
    "and whether one applies usually depends on the industry type and the "
    "insured's claim history. A small business owner generally will not have a "
    "deductible on their policy, while a medical facility or large construction "
    "company may, depending on prior claims experience.",
    ["c0137"], GL, "definition"))

add(make(
    "What size deductible is typical for Property Damage coverage and for "
    "Employee Benefits Liability?",
    "Property Damage coverage frequently carries a small deductible around $250 "
    "to $500, which keeps the insured from filing nuisance claims over accidental "
    "damage to third-party property. Employee Benefits Liability commonly carries "
    "a deductible of around $1,000 even when the General Liability coverage "
    "itself has none, so confirm each included coverage's deductible separately.",
    ["c0137"], GL, "numeric"))

add(make(
    "Which special endorsements are the most common on General Liability "
    "policies?",
    "The most common special endorsements for General Liability are the Per "
    "Project Limit, the Per Location Limit, Additional Insured, Waiver of "
    "Subrogation, Primary/Non-Contributory, and 10 Days Notice of Cancellation.",
    ["c0137"], GL, "endorsement"))

add(make(
    "What does the Per Location Aggregate endorsement do?",
    "It is used when a business has multiple locations or premises with different "
    "risk profiles or exposure levels, and it gives separate aggregates per "
    "location so the limit of liability for one location is not exhausted by "
    "claims arising from another. The endorsement can be scheduled, with a "
    "specific limit assigned to each location, or blanketed, with a single "
    "aggregate limit applying to all locations collectively.",
    ["c0137"], GL, "endorsement"))

# ----------------------------------------------------------------- c0138
add(make(
    "How do I confirm a Per Location Aggregate endorsement is actually on the "
    "policy?",
    "Review the Schedule List of forms located directly after the declarations "
    "section of the policy. That listing is where the Per Location Aggregate "
    "endorsement will appear if it has been applied.",
    ["c0138"], GL, "workflow"))

add(make(
    "What is the Per Project Aggregate endorsement and is it usually blanket or "
    "scheduled?",
    "The Per Project Aggregate endorsement provides a separate aggregate limit of "
    "liability for each specific project or job the insured undertakes, so claims "
    "from one project do not deplete the coverage available for other projects. "
    "It is commonly used in industries where projects have distinct risk "
    "exposures and varying durations, such as construction or contracting, and it "
    "is typically scheduled rather than blanketed. It will appear in the list of "
    "Scheduled Endorsement forms after the declarations section if it applies.",
    ["c0138"], GL, "endorsement"))

add(make(
    "What is an Additional Insured endorsement?",
    "An Additional Insured endorsement extends coverage to entities not named as "
    "insured parties on the policy, such as contractors, subcontractors, "
    "landlords, lenders or vendors. Adding the third party as an Additional "
    "Insured ensures that party is protected in case of a covered liability "
    "arising from the named insured's operations or premises. For example, a "
    "client who hires a construction company may request to be named as an "
    "Additional Insured, so that if an accident during the project causes "
    "property damage or bodily injury the client has coverage under the "
    "construction company's policy.",
    ["c0138"], GL, "endorsement"))

# ----------------------------------------------------------------- c0139
add(make(
    "Why would a landlord or lender ask to be an Additional Insured on my "
    "client's GL policy?",
    "Because they legally own the building or premises, a lender or landlord will "
    "require to be added as an Additional Insured on the client's policy. They "
    "want the policy to extend coverage to them and defend them in the event of "
    "any bodily injury accidents occurring on the premises that are connected to "
    "the insured's operations or are the insured's responsibility to maintain.",
    ["c0139"], GL, "scenario"))

add(make(
    "A contractor's client is demanding additional insured status for ongoing and "
    "completed operations. Why two endorsements?",
    "Because the two endorsements cover different time periods. The ongoing "
    "operations endorsement extends coverage to the additional insured parties "
    "during the course of the project, while the completed operations endorsement "
    "continues coverage for a specific period after the project is complete. "
    "Contractors often encounter this requirement from clients and project "
    "owners, and providing both is how they satisfy the contractual obligation "
    "and protect all parties throughout the project's duration and beyond.",
    ["c0139"], GL, "endorsement"))

add(make(
    "Is one Additional Insured form good for every situation?",
    "No. There are various types of Additional Insured forms, each with different "
    "wording and serving different purposes. Some are designed specifically for "
    "lenders so they can be included as insured parties to protect their "
    "interests in a project or property, and others are for Designated "
    "Organizations, used to give a more general status to a specific company for "
    "liability protection.",
    ["c0139"], GL, "compare"))

# ----------------------------------------------------------------- c0140
add(make(
    "What is the difference between blanket and scheduled Additional Insured "
    "status?",
    "Blanket basis means Additional Insured status applies to any entity as "
    "required by written contract, and this can come as a separate endorsement or "
    "as wording included in a carrier expansion endorsement. A scheduled "
    "endorsement is issued by the carrier and extends Additional Insured status "
    "only to a specific named entity.",
    ["c0140"], GL, "compare"))

add(make(
    "What should I check first when reviewing an Additional Insured endorsement?",
    "Pay attention to the title of the endorsement so you understand who it is "
    "intended to cover, remembering that no one endorsement is meant for all "
    "purposes. To check whether a policy carries Additional Insured status at "
    "all, whether blanket or scheduled, review the Schedule of Endorsements page, "
    "which is normally located after the declarations section of the policy.",
    ["c0140"], GL, "workflow"))

add(make(
    "What does a Waiver of Subrogation endorsement do?",
    "A waiver of subrogation waives the insurer's right to seek recovery from a "
    "third party that may be responsible for a loss covered by the policy. It is "
    "used in situations such as a contractor hired to perform work for a building "
    "owner or tenant, where the parties want to ensure that in the event of a "
    "claim or bodily injury arising from the contractor's operations or work "
    "product, the contractor's carrier cannot seek recovery from the building "
    "owner or tenant.",
    ["c0140"], GL, "endorsement"))

# ----------------------------------------------------------------- c0141
add(make(
    "Where on the policy do I find a waiver of subrogation, and what else might "
    "it be called?",
    "Review the Schedule of Endorsements page located after the declarations "
    "section of the policy. The endorsement may also be labeled as “Waiver Of "
    "Our Right To Recover.” Like Additional Insured, a waiver of subrogation "
    "can apply either on a blanket basis or require a scheduled endorsement.",
    ["c0141"], GL, "workflow"))

add(make(
    "A sub damages a neighboring property, the owner sues the GC, and the GC's "
    "contract waived subrogation in favor of the sub. What happens?",
    "The waiver prevents the general contractor's insurance company from pursuing "
    "a subrogation claim against the subcontractor's insurance company. So even "
    "though the subcontractor's actions caused the damage, the general "
    "contractor's carrier pays the property owner and does not seek reimbursement "
    "from the subcontractor's carrier for the amount paid out.",
    ["c0141"], GL, "scenario"))

# ----------------------------------------------------------------- c0142
add(make(
    "We rented a venue for an event, a guest slipped and sued us and the venue "
    "owner, and the rental agreement required a waiver of subrogation in the "
    "venue's favor. What does that mean for the claim?",
    "The claim will be filed under your own policy, and the waiver prevents your "
    "insurance company from pursuing a subrogation claim against the venue "
    "owner's insurance company. Even though the venue owner may be partially "
    "liable for failing to maintain safe conditions, the waiver means both "
    "insurers handle the claim separately without seeking reimbursement from each "
    "other. The venue required the certificate of liability to show that waiver "
    "as a condition of the rental agreement.",
    ["c0142"], GL, "scenario"))

add(make(
    "What is a Primary and Non-Contributory endorsement?",
    "It is an endorsement added to a General Liability policy stating that the "
    "policy's coverage is primary and that any other insurance available is "
    "non-contributory. It is used where two policies could apply to the same "
    "loss, specifying which carrier pays claims first without regard to other "
    "available insurance, which helps prevent disputes between insurers over "
    "which policy is responsible. It can apply on either a blanket or scheduled "
    "basis and is found in the Schedule of Forms after the Declarations section.",
    ["c0142"], GL, "endorsement"))

# ----------------------------------------------------------------- c0143
add(make(
    "If the GC carries Primary and Noncontributory and the owner sues both the GC "
    "and the sub, how is the claim handled?",
    "The general contractor's coverage takes precedence over the subcontractor's, "
    "so the GC's policy is primary and the subcontractor's is secondary. When the "
    "claim is reported, the general contractor's insurance company handles it as "
    "the primary insurer and provides coverage for the property damage, and the "
    "subcontractor's carrier, being secondary, will not contribute to the "
    "settlement or participate in the claims process.",
    ["c0143"], GL, "scenario"))

add(make(
    "Does Primary and Noncontributory stop the primary carrier from subrogating "
    "against the sub?",
    "No, it does not act the same as a waiver of subrogation. Unless a waiver of "
    "subrogation was also issued, the general contractor's carrier could still "
    "subrogate for the claim amount it paid against the subcontractor's policy, "
    "even though the Primary and Noncontributory endorsement made it pay first.",
    ["c0143"], GL, "compare"))

add(make(
    "What does the 10-Day Notice of Cancellation provision require?",
    "It requires the carrier to give the insured 10 days notice before cancelling "
    "a policy mid-term, and this provision is included in nearly all General "
    "Liability policies for the insured. It can also be issued as a scheduled "
    "endorsement in favor of a certificate holder when required by contract, "
    "meaning the carrier agrees to give that certificate holder 10 days notice "
    "before mid-term cancellation as well, so they can seek alternative coverage "
    "or address the issue that prompted the cancellation.",
    ["c0143"], GL, "numeric"))

# ----------------------------------------------------------------- c0144
add(make(
    "A company required its contractor's certificate to carry a 10-day notice "
    "endorsement in their favor, and the contractor's policy is being cancelled "
    "for non-payment. What happens?",
    "The 10-Day Notice of Cancellation endorsement sends the notice of "
    "cancellation both to the insured contractor and to the company named as "
    "certificate holder. That gives the company the opportunity to act: it can "
    "discuss the issue with the contractor and encourage them to resolve the "
    "premium payment, or find a new contractor who can provide the necessary "
    "coverage.",
    ["c0144"], GL, "scenario"))

add(make(
    "How many digits is a General Liability classification code and what is it "
    "based on?",
    "Each occupation or industry is assigned a unique five-digit classification "
    "code. The code is based on factors such as the nature of the business, the "
    "potential for accidents or injuries, and the level of risk involved, which "
    "is why a construction company and a retail store carry different "
    "classification codes. Carriers use these codes to determine appropriate "
    "premium rates.",
    ["c0144"], GL, "numeric"))

add(make(
    "Who sets the rates for General Liability class codes?",
    "Unlike workers' compensation, the rates for each General Liability "
    "classification code are typically determined by the insurance company "
    "providing the coverage. Each carrier may have its own rate structures and "
    "methodologies for determining premiums based on the classification codes.",
    ["c0144"], GL, "compare"))

# ----------------------------------------------------------------- c0145
add(make(
    "What are the top rating factors that affect a General Liability premium?",
    "The top rating factors are the business operations and classification code, "
    "the location of operations, payroll, revenue or square footage, the use of "
    "subcontractors, and claims history. There are many other underwriting "
    "factors that feed into the final calculated premium, but a change to any one "
    "of these will always affect the premium.",
    ["c0145"], GL, "definition"))

add(make(
    "How do I make sure a policy is classified correctly?",
    "Start by having a thorough understanding of all of the business's "
    "operations. Then identify the proper class code that best reflects the "
    "business's primary operations, meaning the code that reflects the majority "
    "of its activities. Finally, determine whether the business operates in any "
    "other industries or performs other activities that need their own codes. "
    "Getting this right matters because incorrect classification can result in "
    "declined quotes, since not all carriers have an underwriting appetite for "
    "every class code.",
    ["c0145"], GL, "workflow"))

add(make(
    "My client does both roofing and plumbing. Does that go on one class code?",
    "No, a contractor performing both roofing and plumbing work would typically "
    "have separate class codes for each activity, with the roofing work "
    "classified under a roofing-specific code and the plumbing work under its own "
    "plumbing-specific code. Separating them lets the carrier appropriately "
    "assess the risks and set premiums based on the specific exposures of each "
    "class code.",
    ["c0145"], GL, "scenario"))

# ----------------------------------------------------------------- c0146
add(make(
    "How is a real estate company's building and its adjacent tenant parking lot "
    "classified?",
    "The carrier would typically assign separate class codes for the building as "
    "a rented space and for the parking lot or land acreage used by tenants and "
    "visitors. This follows the same principle as a manufacturing company with a "
    "retail store component, which would likely have separate class codes for the "
    "manufacturing operations and the retail operations, because each activity "
    "carries its own risks and exposures warranting specific classification and "
    "underwriting consideration.",
    ["c0145", "c0146"], GL, "scenario"))

add(make(
    "Where can I look up General Liability class codes and descriptions?",
    "There are three resources named for locating GL class codes: the Insurance "
    "Services Office (ISO), which requires a paid subscription; third-party "
    "websites with guides, such as insurancexdate.com; and insurance carrier "
    "portals along with their underwriting departments, which can also be "
    "valuable sources of information.",
    ["c0146"], GL, "workflow"))

add(make(
    "How does location affect a General Liability policy?",
    "General Liability rates depend on the location of the insured's premises, "
    "whether rated by state or by zip code, and all locations must be listed on "
    "the policy in order for coverage to apply. Some carriers are not filed to do "
    "business in certain states and may not legally be able to offer coverage "
    "there. You also need to identify the business operations at each location so "
    "the appropriate classification codes and rates are applied, and any change "
    "to location will result in a change in premium.",
    ["c0146"], GL, "definition"))

add(make(
    "Why is an office or a leased space rated on square footage rather than "
    "payroll?",
    "Because the type of classification used determines the rating exposure. "
    "General Liability exposures are determined by payroll, revenue, or square "
    "footage, and where a carrier is covering a leased space, land, or a low "
    "hazard exposure such as an office, it will use square footage as the primary "
    "rating factor.",
    ["c0146"], GL, "compare"))

# ----------------------------------------------------------------- c0147
add(make(
    "Which rating basis does a carrier use for a contractor versus a manufacturer?",
    "For a contractor risk, or any other business performing services, the "
    "carrier uses payroll as the primary rating factor. For a manufacturing risk, "
    "a brokerage, or consulting services, the carrier uses sales revenue as the "
    "primary rating factor. Either way, any change to payroll, revenue or square "
    "footage results in a change in premium.",
    ["c0147"], GL, "compare"))

add(make(
    "How is the starting base premium on a GL policy calculated?",
    "Each rating exposure is multiplied by the base rate for the corresponding "
    "class code to determine the starting base premium of the policy, before any "
    "additional credits or debits are applied. The rating exposure itself is the "
    "payroll, revenue, or square footage, depending on which classification "
    "applies to the risk.",
    ["c0147"], GL, "workflow"))

add(make(
    "How does using subcontractors affect a General Liability premium?",
    "The use of subcontractors is a significant rating factor that can raise the "
    "premium. Carriers consider the extent to which a business uses "
    "subcontractors in its operations, including any guidelines they have on the "
    "percentage of work that can be subcontracted out, because subcontracting "
    "adds layers of risk and potential liability since the actions and quality of "
    "the subcontractors' work can affect the insured business. A separate "
    "classification code is generally added for subcontractors and it carries a "
    "higher rate.",
    ["c0147"], GL, "definition"))

# ----------------------------------------------------------------- c0148
add(make(
    "How many years of claims history will a carrier want when underwriting GL?",
    "Carriers will normally require up to 5 years of claim history, if it is "
    "available, when underwriting a General Liability policy. Claims history is "
    "always considered in setting premium: a positive history with few or no "
    "significant claims can result in lower premiums because it indicates a lower "
    "risk profile, while a negative history with frequent or severe claims leads "
    "to higher premiums.",
    ["c0148"], GL, "numeric"))

add(make(
    "How is a loss ratio calculated?",
    "A loss ratio is calculated by dividing total incurred losses by total earned "
    "premiums over a specific period, then multiplying by 100: Loss Ratio = "
    "(Total Incurred Losses / Total Earned Premiums) x 100. For example, if a "
    "carrier earned $50,000 in general liability premiums over a year and "
    "incurred $25,000 in losses from claims, the loss ratio is ($25,000 / "
    "$50,000) x 100, which is 50%, meaning 50% of earned premiums went to cover "
    "losses.",
    ["c0148"], GL, "numeric"))

add(make(
    "What loss ratio are underwriters targeting on a General Liability account?",
    "In general, carriers underwrite premium to target a maximum loss ratio "
    "between 50% and 60% in order to remain profitable. For accounts with high "
    "claim frequency or severity, underwriters use the claim history to help "
    "underwrite the policy premium toward that favorable expected loss ratio.",
    ["c0148"], GL, "numeric"))

# ----------------------------------------------------------------- c0149
add(make(
    "On a GL quiz, what is the correct statement about legal requirements for "
    "buying General Liability?",
    "The correct answer is that while there are no legal requirements by law, a "
    "business may still be required to purchase coverage for contract or lease "
    "agreement purposes. It is not true that businesses are required by law to "
    "buy the coverage or face regulatory fines and penalties.",
    ["c0149"], GL, "definition"))

add(make(
    "Quick check: is an Additional Insured endorsement the same as naming someone "
    "as a named insured, or the same as a primary coverage endorsement?",
    "Neither. An Additional Insured endorsement is an extension of coverage to a "
    "third-party entity to protect it against liabilities arising from the "
    "insured's exposures. A named insured listed on the policy, an endorsement "
    "confirming the policy is primary when multiple policies could cover a claim, "
    "and an endorsement providing notice of cancellation to a certificate holder "
    "are all different things.",
    ["c0149"], GL, "compare"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

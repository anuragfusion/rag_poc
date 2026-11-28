"""Wave 14: Workers Compensation (c0325-c0349).

Source: "WC - Training - Part 1 Coverage Fundamentals (1).pptx" -- policy
structure, coverage parts, special endorsements, classification codes and the
rate determination / rating exposure sections.

Volatile-figure exclusions applied: the state owner/officer minimum and
maximum payroll figures in c0344, the per-day statutory fine fragment in
c0325, the NCCI worksheet request fee and the fixed waiver-of-subrogation
dollar fee in c0348/c0349 are all deliberately not used as the hinge of any
pair. Those chunks are covered through their stable mechanics instead.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make  # noqa: E402

WAVE = "14"
WC = "Workers Compensation"
R = []
add = R.append

# ---------------------------------------------------------------- c0325
add(make(
    "Do we have to carry workers comp for our 1099 subcontractors?",
    "In many jurisdictions employers are not required to carry workers "
    "compensation for independent contractors such as 1099 workers, because "
    "those workers are considered self-employed and responsible for their own "
    "insurance, or are employed through another company that already has "
    "coverage in place. The rules vary by jurisdiction, though, and some state "
    "laws will classify these workers as employees rather than independent "
    "contractors, which leaves the business owner liable for workers "
    "compensation benefits if one of them is injured.",
    ["c0325"], WC, "scenario"))

add(make(
    "What is the best practice when a client hires 1099 workers?",
    "The recommended best practice is to have any 1099 worker or subcontractor "
    "show evidence of workers compensation by providing a certificate of "
    "insurance before they begin any work for the company. This matters "
    "because 1099 subcontractors may not have adequate coverage, or any "
    "coverage at all, and would then be unable to cover the costs of a "
    "workplace injury, which can fall back on the hiring business.",
    ["c0325"], WC, "workflow"))

add(make(
    "Why is hiring only 1099 workers instead of W-2 employees risky for a small employer?",
    "Some smaller employers try hiring only 1099 workers rather than W-2 "
    "employees specifically to avoid buying workers compensation insurance, "
    "but it is a risky strategy. The subcontractors may carry inadequate "
    "coverage or none at all and be unable to pay the costs of a workplace "
    "injury, and some state laws will reclassify those workers as employees, "
    "leaving the business owner liable for workers compensation benefits "
    "anyway.",
    ["c0325"], WC, "scenario"))

add(make(
    "Our client is a sole proprietor with no employees. Would they ever need a workers comp policy?",
    "Yes. Even though a sole proprietor without employees may not be required "
    "by law to carry it, they may still need to procure workers compensation "
    "in order to fulfill contract requirements when working with other third "
    "parties.",
    ["c0325"], WC, "scenario"))

# ---------------------------------------------------------------- c0326
add(make(
    "What are the five key components of a workers compensation policy?",
    "A workers compensation policy has five key components: the Declarations, "
    "the Schedule of Classifications, the Scheduled List of Endorsements, the "
    "Insuring Agreement, and the Endorsements. Understanding this structure is "
    "what lets you analyze the coverage effectively, because each section "
    "carries a different piece of the picture.",
    ["c0326"], WC, "definition"))

add(make(
    "What information is shown in the Declarations section of a workers comp policy?",
    "The Declarations section sits at the beginning of the policy and gives "
    "information about the carrier, the insured and the coverage details. It "
    "typically shows carrier information, the policy number, insured "
    "information such as the named insured, mailing address and EIN, agent "
    "information, policy term dates, limits and deductible information, "
    "premium, and the location schedule. It is commonly multiple pages long "
    "and is considered the most informative and important section of the "
    "policy.",
    ["c0326"], WC, "form"))

add(make(
    "What does the Schedule of Classifications page show?",
    "The Schedule of Classifications gives a detailed list of the specific job "
    "classifications or categories that correspond to the business's "
    "operations and employee job duties. Each classification on it is assigned "
    "a unique four-digit numerical code, which helps determine the appropriate "
    "premium rate for that operation or job category, and the page also "
    "provides a complete breakdown of the other premium rating factors used to "
    "arrive at the final premium. Technically it is considered part of the "
    "Declarations section.",
    ["c0326"], WC, "form"))

# ---------------------------------------------------------------- c0327
add(make(
    "What is the Insuring Agreement in a workers comp policy?",
    "The Insuring Agreement is the heart of the policy and outlines the core "
    "coverage the carrier provides. It breaks down further into definitions of "
    "policy terms, the coverage the carrier agrees to pay for in exchange for "
    "the premium, and the conditions setting out the duties and "
    "responsibilities of both the carrier and the insured. Despite a common "
    "belief that all workers compensation policies are the same, each "
    "carrier's Insuring Agreement varies in its wording on coverage, "
    "definitions, conditions and exclusions.",
    ["c0327"], WC, "definition"))

add(make(
    "What are the most common exclusions on a workers compensation policy?",
    "The most common exclusions are liability assumed under contract, punitive "
    "damages or bodily injury to illegal workers, intentional acts, damages "
    "arising from harassment, discrimination or any personnel practices, and "
    "non-work-related injuries. The exclusion language follows each section of "
    "the Insuring Agreement and makes clear what the carrier will not cover.",
    ["c0327"], WC, "exclusion"))

add(make(
    "Are seasonal and volunteer employees always covered under a workers comp policy?",
    "No. Not all carrier policy forms are the same, and some policies will "
    "exclude seasonal or volunteer employees, as well as 1099 contractors. "
    "Because these types of workers are common throughout the United States, "
    "it is important to clarify with the underwriter before binding coverage "
    "and to confirm with the client whether the exposure actually exists.",
    ["c0327"], WC, "exclusion"))

add(make(
    "Where would I look to find a specific endorsement form that was added to a workers comp policy?",
    "Use the Scheduled List of Endorsements. It is considered part of the "
    "Declarations section and outlines any modifications, additions or "
    "exclusions to the standard policy terms and conditions, which makes it a "
    "good reference when you are searching for a specific endorsement form "
    "attached to the policy.",
    ["c0327", "c0326"], WC, "form"))

# ---------------------------------------------------------------- c0328
add(make(
    "What do endorsements do on a workers compensation policy, and where are they located?",
    "Endorsements are modifications or additions to the standard policy terms "
    "and conditions, and they can change coverage limits, extend or restrict "
    "coverage, or introduce special provisions. They are commonly attached at "
    "the end of the policy after the Insuring Agreement, Definitions and "
    "Conditions sections. To review a full list of everything attached without "
    "paging through the policy, refer to the Schedule of Forms in the "
    "Declarations section.",
    ["c0328"], WC, "endorsement"))

add(make(
    "Which endorsements are common on workers compensation policies?",
    "Some common workers compensation endorsements are the Waiver of "
    "Subrogation, the Alternate Employer Endorsement, and the Officer "
    "Exclusion Endorsement. Each modifies the standard policy terms, and they "
    "are covered in more depth in the special policy wording and endorsements "
    "portion of the course.",
    ["c0328"], WC, "endorsement"))

# ---------------------------------------------------------------- c0329
add(make(
    "Is workers compensation written on an occurrence or claims-made basis?",
    "Workers compensation policies are generally written on an occurrence form "
    "basis. That means a claim is covered at any time by the carrier that "
    "insured the company at the time the injury occurred, even if the claim is "
    "filed after the policy expired or after coverage has been moved to a new "
    "carrier.",
    ["c0329"], WC, "definition"))

add(make(
    "An employee hurt his back in December but only filed the claim this year, after we switched carriers. Which carrier handles it?",
    "The carrier that was on the risk when the injury happened handles it, "
    "because workers compensation is written on an occurrence form. In the "
    "course example an employee falls in December of 2022 and injures his "
    "back, does not seek medical attention and does not report it; by February "
    "of 2023 he is still in pain and his physician recommends physical "
    "therapy, so he files a claim. The company's policy had been with Hartford "
    "at the time of the injury but expired on January 1st, 2023 and the agent "
    "moved coverage to Travelers. The claim is still filed with Hartford, "
    "because the injury occurred during the Hartford policy term.",
    ["c0329"], WC, "scenario"))

add(make(
    "What does Part A of a workers compensation policy cover?",
    "Part A, also called Part 1 or Workers Compensation, provides benefits to "
    "employees who are injured or become ill because of their job. Those "
    "benefits can include payment for medical expenses, lost wages and "
    "disability benefits. It operates as a no-fault system, so in most cases "
    "benefits are provided regardless of who was at fault for the injury or "
    "illness, unless something is specifically excluded under the terms of the "
    "policy.",
    ["c0329"], WC, "definition"))

# ---------------------------------------------------------------- c0330
add(make(
    "What is Part B employers liability on a workers comp policy?",
    "Part B, also called Part 2 or Employers Liability, covers the employer if "
    "it is sued by an employee over a work-related injury or illness, and can "
    "pay legal fees, court costs and damages awarded to the employee. It "
    "matters because Part A may not provide full coverage for every type of "
    "claim and the employer can still be held responsible for injuries or "
    "illnesses that are not covered, so Part B is included to fill those gaps.",
    ["c0330"], WC, "definition"))

add(make(
    "What is the difference between Part A and Part B of a workers comp policy?",
    "Part A is the workers compensation benefit itself: it pays the injured "
    "employee for medical expenses, lost wages and disability benefits on a "
    "no-fault basis, regardless of who caused the injury. Part B, employers "
    "liability, protects the employer rather than the employee, responding "
    "when an employee sues the employer over a work-related injury or illness "
    "and covering legal fees, court costs and damages awarded. Part B exists "
    "because Part A may not cover every type of claim, leaving the employer "
    "exposed to injuries or illnesses that fall outside it.",
    ["c0329", "c0330"], WC, "compare"))

add(make(
    "What is stop-gap liability on a workers compensation policy?",
    "Stop-gap liability is an additional coverage option that protects the "
    "insured business against liability arising from injuries or illnesses "
    "suffered by a 1099 contractor or subcontractor while performing work for "
    "that business. It exists because employers generally are not required to "
    "cover those workers, but if the contractor carries no insurance of their "
    "own and the business's own policy excludes or does not extend to 1099 "
    "contractors, there is a gap. Stop-gap bridges it and shields the business "
    "from the legal and financial consequences of such an incident.",
    ["c0330"], WC, "definition"))

add(make(
    "Our client uses subs who may not carry their own comp. What should I do before binding?",
    "Confirm with the carrier's underwriter whether coverage can be extended "
    "to the 1099 contractors or subcontractors in the event they do not carry "
    "their own insurance, or whether stop-gap coverage should be added to the "
    "policy instead. Whether a gap exists depends on the carrier's specific "
    "exclusions, since a workers compensation policy may simply not extend to "
    "1099 contractors or may exclude them outright.",
    ["c0330"], WC, "workflow"))

# ---------------------------------------------------------------- c0331
add(make(
    "What are the typical policy limits on a workers compensation policy?",
    "Typical workers compensation limits are $100,000, $500,000 or "
    "$1,000,000. On the declarations page the limit is broken into three "
    "categories, shown for example as $1,000,000 per accident, $1,000,000 per "
    "disease and $1,000,000 policy aggregate.",
    ["c0331"], WC, "numeric"))

add(make(
    "What is the difference between the per accident, per disease and aggregate limits?",
    "The per accident limit is the most the carrier will pay for each accident "
    "or occurrence, so with a $1 million per-accident limit the carrier pays "
    "up to $1 million for that one accident. The per disease limit is the most "
    "payable for all claims related to a single disease or illness, so if "
    "several employees develop lung disease from the same hazardous material "
    "exposure, a $1 million disease limit applies across all of their claims. "
    "The aggregate limit is the most payable for all claims during the policy "
    "period: with a $1 million aggregate and claims totaling $2 million, the "
    "policy pays $1 million and the employer is responsible for the rest.",
    ["c0331"], WC, "compare"))

add(make(
    "How can a client get higher workers comp limits than the policy provides?",
    "Additional limits of coverage can be purchased through an Umbrella "
    "Liability policy. This may be required for companies that are larger or "
    "whose operations carry higher risk hazards, such as construction or "
    "manufacturing.",
    ["c0331"], WC, "scenario"))

# ---------------------------------------------------------------- c0332
add(make(
    "Do workers compensation policies carry a deductible?",
    "Most workers compensation policies have no deductible. It is possible, "
    "though, for a deductible on medical expenses to be added for large "
    "businesses or for businesses with a severe claim history, as a way of "
    "bringing premium costs down.",
    ["c0332"], WC, "definition"))

add(make(
    "What does a waiver of subrogation endorsement do on a workers comp policy?",
    "A waiver of subrogation waives the carrier's right to seek recovery from "
    "a third party that may be responsible for a loss covered by the policy. "
    "It is used primarily where a contractor is hired to perform work for "
    "another party, or where two parties have agreed to indemnify each other "
    "and want to be sure neither one's carrier can pursue the other after a "
    "loss.",
    ["c0332"], WC, "endorsement"))

add(make(
    "Why do owners and officers so often exclude themselves from the workers comp policy?",
    "The Partners, Officers, Owners and Others Exclusion endorsement allows "
    "owners and officers of a company to be either included or excluded for "
    "coverage, and it is typical for them to exclude themselves and their "
    "payroll in order to reduce premium. That works because the policy itself "
    "is rated off payroll, so taking their payroll out of the rating basis "
    "lowers the premium.",
    ["c0332", "c0335"], WC, "endorsement"))

add(make(
    "What is the difference between a blanket and a scheduled waiver of subrogation?",
    "A blanket waiver of subrogation applies to any entity as required by "
    "written contract, so no individual party has to be named. A scheduled "
    "waiver endorsement instead schedules a specific entity onto the policy, "
    "confirming that the waiver applies only to that entity. Waivers can be "
    "written either way depending on the policy.",
    ["c0332", "c0333"], WC, "compare"))

# ---------------------------------------------------------------- c0333
add(make(
    "How do I check whether a workers comp policy carries a waiver of subrogation?",
    "Review the Schedule of Endorsements page, which is normally located after "
    "the declarations section of the policy. The endorsement may not be "
    "labeled with the words waiver of subrogation at all, so look also for a "
    "form titled Waiver Of Our Right To Recover.",
    ["c0333"], WC, "workflow"))

add(make(
    "A sub's employee was injured on our insured's job site and the sub's carrier paid the claim. Can that carrier come after our insured?",
    "Not if the subcontractor's policy carries a waiver of subrogation in "
    "favor of your insured. In the course example, ABC Construction hires "
    "Premier Construction as an electrical subcontractor and requires a "
    "certificate of insurance including a waiver of subrogation for workers "
    "compensation. A Premier employee suffers a severe electrical shock from "
    "faulty wiring and files a workers compensation claim against Premier. "
    "Because the waiver was issued for ABC Construction, Premier's carrier "
    "cannot seek reimbursement from ABC's carrier for what it paid the injured "
    "employee, which protects ABC from potential liability and keeps its "
    "premiums from being hit.",
    ["c0333"], WC, "scenario"))

# ---------------------------------------------------------------- c0334
add(make(
    "A temp agency worker was hurt on our client's machinery. Whose comp policy pays, and can that carrier subrogate against us?",
    "The staffing agency's workers compensation carrier pays, and with a "
    "waiver of subrogation in place it cannot pursue your client. In the "
    "course example, ABC Staffing assigns an employee to XYZ Manufacturing and "
    "issues proof of insurance including a waiver of subrogation for workers "
    "compensation. The employee suffers a serious hand injury operating a "
    "machine at the plant; ABC Staffing's carrier covers the medical expenses "
    "and wage replacement even though the injury happened while the worker was "
    "performing work for XYZ. Because of the waiver, the carrier cannot pursue "
    "subrogation against XYZ even if the accident was caused by the plant's "
    "negligence, so XYZ's own coverage stays separate and its premiums are "
    "unaffected.",
    ["c0334"], WC, "scenario"))

add(make(
    "A vendor's delivery driver slipped on our insured's wet floor. Does our insured's premium get hit?",
    "Not where the vendor's policy carries a waiver of subrogation in favor of "
    "your insured. In the course example, SuperMart has a contract with "
    "FreshGoods, a vendor supplying products and services. A FreshGoods "
    "employee slips and falls on a wet floor while making a delivery to "
    "SuperMart and injures his back, then files a workers compensation claim "
    "against FreshGoods' insurance. Because FreshGoods' policy includes a "
    "waiver of subrogation in favor of SuperMart, the carrier cannot seek "
    "reimbursement from SuperMart's carrier even though the injury was caused "
    "by the wet floor at SuperMart's location, so SuperMart's own workers "
    "compensation coverage is unaffected.",
    ["c0334"], WC, "scenario"))

add(make(
    "What is an Alternate Employers Endorsement and when is it used?",
    "The Alternate Employers Endorsement provides coverage for employees who "
    "perform work for more than one company during the course of their "
    "employment, and it specifies who will provide coverage if the employee is "
    "injured while working for the alternate employer. It is used in "
    "situations like temporary staffing agencies, professional employer "
    "organizations (PEOs), or where the same owner has more than one company "
    "and shares employees between them. In effect it extends the workers "
    "compensation coverage to injuries that happen while the employee is "
    "working for a company other than their primary employer.",
    ["c0334", "c0335"], WC, "endorsement"))

# ---------------------------------------------------------------- c0335
add(make(
    "Can an Alternate Employers Endorsement be written on a blanket basis?",
    "No. Unlike a waiver of subrogation, an Alternate Employers Endorsement is "
    "never issued on a blanket basis and must always be endorsed and scheduled "
    "on the policy.",
    ["c0335"], WC, "endorsement"))

add(make(
    "Are owners and officers automatically included for workers comp coverage?",
    "It depends on the state and on the structure of the business, such as an "
    "LLC versus a corporation, since owners and officers can be either "
    "automatically included or automatically excluded depending on those two "
    "things. If owners or officers want to be excluded, it generally must be "
    "endorsed onto the policy by having the owner or officer sign an Officers "
    "Exclusion Form at the time coverage is bound.",
    ["c0335"], WC, "scenario"))

add(make(
    "How do I confirm from the policy whether the owners are excluded?",
    "Check the List of Endorsements section of the policy. The exact name of "
    "the form varies by carrier, but it will usually carry the words Officers, "
    "Owners, or Partners Exclusion, often abbreviated EXCL, in the form name.",
    ["c0335"], WC, "workflow"))

# ---------------------------------------------------------------- c0336
add(make(
    "How are workers compensation classification codes assigned?",
    "Each occupation or industry is assigned a unique four-digit "
    "classification code based on factors such as physical demands, "
    "occupational hazards and the potential injuries involved. Carriers use "
    "these codes to classify risk hazards across industries and to rate "
    "policies accordingly, so that premiums align with the level of risk tied "
    "to that occupation. Construction workers, for instance, carry a different "
    "code than office administrators because their job duties and injury risk "
    "differ.",
    ["c0336"], WC, "definition"))

add(make(
    "What does NCCI do, and how does it set workers comp rates?",
    "The National Council on Compensation Insurance (NCCI) determines most "
    "annual workers compensation rates for each class code through a process "
    "called rate-making. Each year it conducts extensive research, collects "
    "data from insurance carriers, and weighs factors such as loss experience, "
    "claim costs, medical expenses and industry trends to establish "
    "actuarially sound rates for each industry class code. It then submits "
    "those proposed rates to each state's regulatory body or Department of "
    "Insurance for review, to confirm they comply with state laws and "
    "regulations.",
    ["c0336"], WC, "definition"))

add(make(
    "Which states have their own independent workers comp rating bureaus instead of using NCCI?",
    "Not every state uses NCCI for rate determination; some have their own "
    "independent rating bureaus or adopt a different rating system entirely. "
    "The states with independent rating bureaus are California, Delaware, "
    "Indiana, Massachusetts, Michigan, Minnesota, New Jersey, New York, North "
    "Carolina, Pennsylvania, Texas and Washington.",
    ["c0336"], WC, "numeric"))

# ---------------------------------------------------------------- c0337
add(make(
    "If class codes are standardized, why do two carriers quote different premiums for the same code?",
    "Carriers always use the same four-digit class codes when classifying "
    "industries or occupations, but the rate attached to a class code varies "
    "by carrier and by state. The 8810 class code rate used in California will "
    "differ from the 8810 rate in New York, and the 8810 rate used by "
    "Travelers may differ from the 8810 rate used by Hartford in the same "
    "state.",
    ["c0337"], WC, "compare"))

add(make(
    "How do carriers end up with their own workers comp rates?",
    "After the rates are reviewed and approved by each state regulatory body "
    "or rating bureau, carriers are given the new rates for each class code to "
    "serve as a guideline for determining appropriate premiums. Beyond that, "
    "some states allow carriers to file their own rates provided those rates "
    "align with the state's requirements, which lets a carrier offer "
    "competitive pricing based on its own risk assessment of a specific "
    "business or industry.",
    ["c0337"], WC, "workflow"))

# ---------------------------------------------------------------- c0338
add(make(
    "Where can I look up a workers comp class code and the job duties it includes?",
    "There are three resources. The National Council on Compensation Insurance "
    "(NCCI) at www.ncci.com is the most common one. You can also use the "
    "individual state rating bureau or state Department of Insurance websites. "
    "Insurance carriers and their underwriting departments are a third "
    "valuable source of information.",
    ["c0338", "c0337"], WC, "workflow"))

add(make(
    "What are the main factors that affect a workers compensation premium?",
    "The top rating factors are the business operations and classification "
    "code, the location of operations, payroll, employee job duties and "
    "payroll classification, owner or officer exclusion, claims history, the "
    "Experience Rating Modification (ERM), and the carrier's own rating "
    "factors. Many underwriting factors feed the final calculated premium, but "
    "these are the ones that drive it, and a change to any one of them will "
    "always affect the premium.",
    ["c0338"], WC, "definition"))

# ---------------------------------------------------------------- c0339
add(make(
    "How do I make sure a workers comp policy is classified properly?",
    "Work through three steps. First, develop a thorough understanding of all "
    "of the business's operations and its employee job duties. Second, "
    "identify the class code that best reflects the business's primary "
    "operations, meaning the majority of its activities; that is the Primary "
    "Classification Code. Third, determine whether any other services or job "
    "duties exist apart from the primary operations and add a secondary class "
    "code for each. The most popular secondary classifications are "
    "clerical/office staff such as receptionists, bookkeepers and executives, "
    "outside salesmen, and driver or delivery.",
    ["c0339"], WC, "workflow"))

add(make(
    "What happens if a business is classified under the wrong class code at quoting?",
    "Choosing the right classification code is essential because different "
    "class codes carry different rates, so the wrong code rates the premium "
    "incorrectly. Proper classification is also what makes an accurate carrier "
    "quote possible: incorrect classification can result in declined quotes, "
    "since not all carriers have an underwriting appetite for every class "
    "code.",
    ["c0339"], WC, "scenario"))

# ---------------------------------------------------------------- c0340
add(make(
    "How would I class a general contractor that also does some plumbing and electrical and has office staff?",
    "You would use a primary code for the main construction operations plus "
    "secondary codes for each additional exposure. In the course example, "
    "Premier Construction Company builds structures such as office complexes "
    "and industrial facilities, sometimes installs new plumbing and electrical, "
    "and has office employees handling bookkeeping, billing and phones. The "
    "primary class code is 5645 for Construction or Erection, which covers the "
    "building of structures. You then add 5183 for Plumbing and 5190 for "
    "Electrical to capture that exposure, and 8810 Clerical or Office for the "
    "administrative operations.",
    ["c0340"], WC, "scenario"))

add(make(
    "What class code is Clerical or Office?",
    "8810 is the Clerical or Office classification code. It is one of the most "
    "common secondary class codes, added alongside a business's primary code "
    "to capture the administrative operations such as bookkeeping, billing and "
    "phones.",
    ["c0340", "c0339"], WC, "numeric"))

# ---------------------------------------------------------------- c0341
add(make(
    "What class codes would a restaurant need?",
    "In the course example, Jalapeños is a Mexican restaurant with dine-in "
    "service that sometimes caters special occasions; the husband owner "
    "manages operations including most of the cooking, and the wife handles "
    "bookkeeping, ordering food and supplies, and vendor issues. The primary "
    "code is 9082, which per the classification definition picks up all "
    "operations of the restaurant including the cooking, waitstaff and "
    "occasional catering. Because the wife handles the clerical duties, you "
    "would also add 8810 Clerical or Office to capture the administrative "
    "operations.",
    ["c0341"], WC, "scenario"))

add(make(
    "Does occasional catering need its own class code on a restaurant policy?",
    "In the course example it does not. The restaurant's primary 9082 "
    "classification picks up all of the operations of the restaurant, "
    "including the cooking, the waitstaff and the occasional catering, "
    "according to the classification definition. The separate code added in "
    "that example was 8810 Clerical or Office, for the owner's spouse handling "
    "bookkeeping and ordering.",
    ["c0341"], WC, "scenario"))

# ---------------------------------------------------------------- c0342
add(make(
    "Why does it matter which states are listed on a workers comp policy?",
    "All applicable locations must be listed on the policy, both for premium "
    "and for claims purposes, so you need to know whether the business has "
    "operations in multiple states or has remote employees living in a state "
    "other than the business location. States have different rules and "
    "regulations for workers compensation, and coverage may not apply if an "
    "employee is injured in a state or location that is not listed on the "
    "policy. Some carriers are also not filed to do business in certain states "
    "and may not legally be able to offer coverage there.",
    ["c0341", "c0342"], WC, "scenario"))

add(make(
    "We have one employee working from home in another state. How do we handle that on the comp policy?",
    "Where the company has no physical location in that state but has an "
    "employee performing remote work who resides there, you add the employee's "
    "home address as a location for the business in order to pick up coverage. "
    "You then add the appropriate classification code for the job duties that "
    "employee is performing.",
    ["c0342"], WC, "workflow"))

add(make(
    "What counts as payroll for workers compensation rating?",
    "Payroll is the total wages including regular wages, overtime, bonuses, "
    "commissions, holiday pay, PTO and sick pay. It is counted for all W-2 "
    "employees, for owners and officers unless they are excluded from the "
    "policy, and for 1099 workers unless they carry their own workers "
    "compensation insurance. Carriers use that payroll to assess the potential "
    "risk exposure and calculate the premium.",
    ["c0342"], WC, "definition"))

# ---------------------------------------------------------------- c0342 / c0343
add(make(
    "How is the base premium on a workers comp policy actually calculated?",
    "The carrier multiplies the total payroll by the class code rate and "
    "divides by 100, which gives a base premium before the other rating "
    "factors are applied. Using the course example with the 8810 clerical "
    "rate: Payroll $200,000 x 0.12 = $24,000 / 100 = $240 premium.",
    ["c0342", "c0343"], WC, "numeric"))

add(make(
    "Why does it matter if our payroll estimate is off at the time we bind?",
    "Accurate payroll estimates are what make the premium calculation correct "
    "in the first place, since premium is driven by payroll times the class "
    "code rate. More importantly, every workers compensation policy is audited "
    "at the end of the policy term, and any discrepancies between the "
    "estimates and the actual figures can lead to additional premium charges.",
    ["c0343"], WC, "workflow"))

# ---------------------------------------------------------------- c0343
add(make(
    "What happens if clerical employees get lumped into the business's primary class code?",
    "The business ends up paying more premium than its actual exposure calls "
    "for. In the course example, clerical employees who belong in the 8810 "
    "Office class code at a 0.12 rate are instead lumped into the business's "
    "primary Plastic Manufacturing 4459 class code at a 4.42 rate, so the "
    "business is charged a higher premium than it needs to be. Misclassifying "
    "employees can also work the other way and create coverage gaps.",
    ["c0343"], WC, "scenario"))

add(make(
    "How do I split payroll across multiple class codes on a policy?",
    "Where a policy uses several class codes, break the estimated payroll down "
    "into each classification you have identified, categorizing employee "
    "payroll into the proper class code based on each employee's specific job "
    "duties. That usually involves a conversation with the client to confirm "
    "the number of employees and the estimated payroll for each class code. "
    "Have that discussion annually to pick up changes to employee job duties, "
    "adjust the payroll estimates into the proper classifications, and ask "
    "about any new employees hired, since any change to payroll classification "
    "will affect the premium.",
    ["c0343"], WC, "workflow"))

# ---------------------------------------------------------------- c0344
add(make(
    "Why do states set minimum and maximum payroll amounts for included owners and officers?",
    "They exist to solve two rating problems. A minimum payroll is required "
    "where an owner does not take a formal payroll and instead uses company "
    "profits as compensation; without a minimum there would be nothing to rate, "
    "so the carrier applies a minimum payroll amount to capture the exposure. "
    "A maximum payroll caps the amount of payroll rated for an owner or "
    "officer with a very high salary, which encourages them to include "
    "themselves for coverage and keeps premiums reasonable. Both amounts vary "
    "by state and change each year, so they must be checked against the "
    "state's workers compensation regulatory department website or through "
    "NCCI.",
    ["c0344"], WC, "definition"))

add(make(
    "What do I need to know before rating an owner who wants to be included on the comp policy?",
    "Whether the owners and officers are including or excluding themselves is "
    "required information before you can rate a workers compensation policy. "
    "If they want to be included, you need the estimated annual payroll for "
    "each one, and you need to place that payroll into the right "
    "classification code based on their actual job duties and functions. If an "
    "owner takes no formal payroll or an exceptionally high salary, the "
    "state's minimum or maximum payroll rules come into play, and those "
    "amounts must be verified for the current year with the state or NCCI.",
    ["c0344"], WC, "workflow"))

# ---------------------------------------------------------------- c0345
add(make(
    "What form does an officer sign to be excluded from workers comp coverage?",
    "The owner or officer must sign an Officers Exclusion Form at the time the "
    "policy is written. Once it is signed, the Owners, Partners, Officers "
    "Exclusion endorsement is added to the policy and lists each individual "
    "excluded from coverage. Their payroll is then not used when rating the "
    "policy and is excluded at audit as well.",
    ["c0345"], WC, "form"))

add(make(
    "How far back do carriers look at claims when underwriting workers comp?",
    "Carriers will normally require up to 5 years of claim history, if it is "
    "available, when underwriting a workers compensation policy. Claims "
    "history is a significant rating factor: a positive history with few or no "
    "significant claims indicates a lower risk profile and can produce lower "
    "premiums, while a history with frequent or severe claims leads to higher "
    "premiums because the business is perceived as higher risk.",
    ["c0345"], WC, "numeric"))

# ---------------------------------------------------------------- c0346
add(make(
    "How is a loss ratio calculated, and what do carriers target on workers comp?",
    "The loss ratio is the total incurred losses divided by the total earned "
    "premiums over a period, multiplied by 100. For example, if a carrier "
    "earned $1,000,000 in workers compensation premiums over a year and "
    "incurred $500,000 in losses from claims, the loss ratio is $500,000 "
    "divided by $1,000,000, which is 0.5, times 100, giving 50% - meaning 50% "
    "of the earned premium went to cover losses. Carriers generally underwrite "
    "premium to target a maximum loss ratio between 50% and 60% in order to "
    "remain profitable.",
    ["c0345", "c0346"], WC, "numeric"))

add(make(
    "What does a business have to meet to qualify for an experience modification rating?",
    "To qualify for an Experience Modification Rating (EMR) a business must "
    "meet a minimum number of years in business, usually 3 years, a minimum "
    "payroll charged, which varies by state, and a minimum policy premium, "
    "which also varies by state. NCCI performs the EMR calculation for most "
    "states, except those that have their own rating bureau.",
    ["c0346"], WC, "numeric"))

add(make(
    "What information goes into the EMR calculation and what is shown on the worksheet?",
    "The Experience Modification Rating (EMR) calculation uses several "
    "factors, including the actual claims incurred by the business, the earned "
    "premiums, the payrolls, and the average expected losses for that "
    "industry. The worksheet also lists the business's payroll classifications "
    "and audited payrolls for up to the past 3 full policy years. It will not "
    "include the current policy term, because that term is still in force and "
    "has not yet been completed.",
    ["c0346"], WC, "form"))

# ---------------------------------------------------------------- c0347
add(make(
    "What does an EMR above or below 1.00 mean?",
    "The experience modification rate is benchmarked against 1.00. If the "
    "business's claims history is worse than the industry average its EMR will "
    "be greater than 1.00, indicating increased risk and producing a higher "
    "premium; if the claims history is better than average the EMR will be "
    "less than 1.00 and the premium is reduced. Any factor below 1.00 "
    "generates a credit percentage applied for each point, and any factor "
    "above 1.00 generates a debit percentage for each point.",
    ["c0347"], WC, "numeric"))

add(make(
    "Our client's mod came back at .86. What does that do to the premium?",
    "A .86 experience modification factor results in a credit of -14% applied "
    "to the policy, because .86 is fourteen points less than 1.00. Each point "
    "below 1.00 generates a credit percentage, which is how the final "
    "modification factor determines whether the policy carries credits or "
    "debits.",
    ["c0347"], WC, "scenario"))

# ---------------------------------------------------------------- c0348
add(make(
    "When does NCCI issue the new experience mod for the coming year?",
    "NCCI updates the EMR factor for the following year after 6 months into "
    "the business's current policy cycle. The delay is because NCCI has to "
    "wait for payroll, classification and claim data from the previous term to "
    "be reported by the insurance carriers before it can complete its rating "
    "process. A copy of the new worksheet is then mailed directly to the "
    "insured for their records once available.",
    ["c0348"], WC, "workflow"))

add(make(
    "How do I get a copy of a client's EMR worksheet if they lost theirs?",
    "There are two routes. You can request it from the NCCI website or the "
    "individual state rating bureau, but this is not free and there is a "
    "charge for each worksheet requested; if you are not the current agent of "
    "record for the policy you also have to provide NCCI with a written "
    "authorization form showing the business's approval to obtain their "
    "information. The suggested route is simply to ask the current carrier to "
    "send you a copy, which is free.",
    ["c0348"], WC, "workflow"))

# ---------------------------------------------------------------- c0348 / c0349
add(make(
    "What is an ERM-14 used for?",
    "The ERM-14 is the document used when a business undergoes a significant "
    "change or needs to reset its Experience Modification Rating (EMR) factor. "
    "Qualifying circumstances include a change in ownership such as a sale or "
    "transfer, where the EMR should be reset to reflect the new ownership's "
    "claims history; a merger or acquisition, where the form is used to "
    "consolidate the payroll and claims history of both entities into a new "
    "EMR; and consolidation of multiple entities operating under separate "
    "workers compensation policies into a single EMR calculation.",
    ["c0348", "c0349"], WC, "form"))

add(make(
    "Why would a business want to reset its experience modification rating?",
    "Resetting the EMR lets the business start with a clean slate. It can then "
    "establish its own claims history and potentially benefit from a more "
    "favorable EMR that aligns with its specific operations and its risk "
    "management efforts, rather than carrying forward the experience of a "
    "prior owner or a predecessor entity.",
    ["c0349"], WC, "definition"))

# ---------------------------------------------------------------- c0349
add(make(
    "What other carrier rating factors get applied after the base premium?",
    "Once a base premium is developed, the carrier applies further factors to "
    "reach the final premium. These include the Expense Constant, a fixed fee "
    "added to the premium and typically based on a percentage of the estimated "
    "premium; the cost of a Waiver of Subrogation, charged as a percentage of "
    "premium or as a fixed fee depending on the nature of the insured's "
    "operations; Terrorism coverage; Catastrophe coverage; an Increase in "
    "Limits charge; and a Schedule Credit or Debit applied by the "
    "underwriter.",
    ["c0349"], WC, "definition"))

add(make(
    "How is the charge for increasing workers comp limits calculated?",
    "The cost for increasing policy limits over $100,000 is calculated by "
    "applying a predetermined percentage rate to the difference between the "
    "standard limits and the increased limits. It is one of the carrier rating "
    "factors applied after the base premium has been developed.",
    ["c0349"], WC, "numeric"))

add(make(
    "How do carriers price terrorism and catastrophe coverage on a workers comp policy?",
    "Terrorism coverage is priced based on the insured's exposure to potential "
    "terrorist acts, taking into account factors such as location and the size "
    "of the business. Catastrophe coverage is priced on the insured's "
    "vulnerability to catastrophic events, considering factors like "
    "geographical location, the nature of the business, and the limits of "
    "coverage chosen. Both are applied on top of the base premium as carrier "
    "rating factors.",
    ["c0349"], WC, "compare"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

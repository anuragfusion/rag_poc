"""Wave 07: General Liability, Homeowners, Professional Liability (c0150-c0174).

Sources: "GL- Training - Part 1 Coverage Fundamentals" (knowledge-check quiz
slides), "Homeowners Construction Type", the NAIC "A Consumer's Guide to Home
Insurance", and "PL- Training - Part 1 and Part 2".

Chunks c0156, c0157 and c0158 are skipped: NAIC front matter, copyright page
and table of contents, with no insurance substance. The NAIC material is
consumer-facing; pairs here are written to teach the underlying coverage
mechanics rather than the brochure's "ask your agent" framing.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make  # noqa: E402

WAVE = "07"
GL = "General Liability"
HO = "Homeowners"
PL = "Professional Liability"
R = []
add = R.append

# ---------------------------------------------------------------- c0150
add(make(
    "What is a waiver of subrogation endorsement?",
    "A waiver of subrogation endorsement waives the insurance company's right "
    "to recover damages from a third party in the event of a loss. Without it, "
    "the carrier that pays a claim can pursue the party it believes was "
    "responsible; with the waiver on the policy, it gives up that right against "
    "the named party. It is not an endorsement that lets the carrier sue a "
    "third party on the insured's behalf, and it is distinct from a primary and "
    "non-contributory endorsement, which deals with which policy responds first "
    "when more than one may apply.",
    ["c0150"], GL, "endorsement"))

add(make(
    "What does Damage to Rented Premises coverage actually cover?",
    "Damage to Rented Premises coverage protects against damage to rented or "
    "leased space. It is about the premises the insured occupies under a lease, "
    "not about rented equipment, and it is not a landlord's coverage for damage "
    "the landlord causes to a property they rent out.",
    ["c0150"], GL, "definition"))

add(make(
    "What's the difference between blanket additional insured and scheduled "
    "additional insured?",
    "Blanket additional insured covers all parties as required by contract, "
    "while scheduled additional insured only covers parties that are "
    "specifically listed on the policy. The practical consequence is that a "
    "scheduled form requires an endorsement change each time a new party has to "
    "be added, whereas a blanket form picks up any party the insured is "
    "contractually obligated to name.",
    ["c0150"], GL, "compare"))

# ---------------------------------------------------------------- c0151
add(make(
    "What is a primary and non-contributory endorsement?",
    "It is an endorsement that makes the policyholder's insurance the primary "
    "coverage in the event of a loss when more than one policy may apply. "
    "Rather than the two policies sharing the loss, the policy carrying the "
    "endorsement responds first and does not seek contribution from the other "
    "insurance. It does not make the policyholder responsible for all damages "
    "regardless of fault, and it does not require the policyholder to pay "
    "damages out of pocket before other insurance can be accessed.",
    ["c0151"], GL, "endorsement"))

add(make(
    "A certificate holder is asking us for 10-day notice of cancellation. What "
    "are they actually asking for?",
    "They are asking for an endorsement that requires the insurer to give the "
    "certificate holder at least 10 days' notice before cancelling the policy. "
    "The obligation runs from the carrier to the certificate holder, so the "
    "third party learns that the insured's coverage is going away rather than "
    "finding out after the fact. It is not an endorsement obligating the "
    "policyholder to notify the carrier before cancelling.",
    ["c0151"], GL, "endorsement"))

add(make(
    "Which of these is not a common coverage on a general liability policy: "
    "personal and advertising injury, products-completed operations, business "
    "interruption, or medical payments?",
    "Business interruption is the odd one out. Personal and Advertising Injury, "
    "Products-Completed Operations and Medical Payments are all common "
    "coverages included in a general liability policy, but business "
    "interruption is not one of them.",
    ["c0151"], GL, "exclusion"))

add(make(
    "Why does it matter whether a General Liability policy is written on a "
    "claims-made or an occurrence form?",
    "It matters for several reasons at once. If the policy is claims-made, all "
    "incidents or known claims should be reported to the carrier prior to "
    "policy expiration, and it is important to carry over the retroactive date "
    "of coverage to any new or renewal policy. The form basis also matters for "
    "ordinary marketing and servicing purposes, so an agent needs to identify "
    "it on every account.",
    ["c0151"], GL, "workflow"))

# ---------------------------------------------------------------- c0152
add(make(
    "What's the difference between a claim and an incident?",
    "An incident is an event that occurs which could potentially turn into a "
    "claim, while a claim is a formal written demand for monetary damages in "
    "the form of a lawsuit or legal notice. The distinction matters on "
    "claims-made business, where an incident that has not yet become a demand "
    "for money may still need to be reported to the carrier.",
    ["c0152"], GL, "compare"))

add(make(
    "What is the difference between a Claims-Made Reported (CMR) form and a "
    "Claims-Made Incident Sensitive form?",
    "A Claims-Made Reported form requires both that the incident causing the "
    "claim occur within the policy period and that the claim be reported within "
    "the policy period. A Claims-Made Incident Sensitive form requires only "
    "that the incident occur and be reported during the policy period, so the "
    "resulting claim itself does not have to arrive before expiration. Neither "
    "behaves like an occurrence form, which provides coverage for an incident "
    "regardless of when it is reported.",
    ["c0152"], GL, "compare"))

add(make(
    "What is the purpose of the retroactive date on a claims-made policy?",
    "The retroactive date extends coverage to incidents that occurred prior to "
    "the policy's effective date, going back to the specific retroactive date "
    "shown on the policy. It is what allows an insured who has carried "
    "continuous claims-made coverage to respond to an older incident that only "
    "produces a claim today, which is why the date has to be carried over to "
    "any new or renewal policy.",
    ["c0152", "c0151"], GL, "definition"))

# ---------------------------------------------------------------- c0153
add(make(
    "When would an insured buy an Extended Reporting Period or tail coverage?",
    "An insured buys an Extended Reporting Period (ERP), also called tail "
    "coverage, when they need additional time to report claims that occurred "
    "during the policy period. It is a reporting extension on a claims-made "
    "policy, not a way to cover incidents that happen after expiration, not an "
    "increase in policy limits, and not an extension of the policy term "
    "itself.",
    ["c0153"], GL, "definition"))

add(make(
    "What are the primary rating factors on a General Liability policy?",
    "Sales or revenue, payroll and square footage are the primary rating "
    "factors on a General Liability policy. Employee job titles and duties are "
    "not a primary GL rating factor, even though that kind of detail drives "
    "rating on other lines.",
    ["c0153"], GL, "numeric"))

add(make(
    "Why do we have to get every one of the client's locations listed on the "
    "General Liability policy?",
    "For all of the usual reasons together: some carriers may not be filed to "
    "provide coverage in certain states, listing every location ensures proper "
    "coverage for all client premises and exposures, and locations rate "
    "differently by state or even by ZIP code. Leaving a location off can "
    "therefore produce both a coverage gap and an incorrect premium.",
    ["c0153"], GL, "workflow"))

add(make(
    "A general contractor wants to make sure a sub he hires can't subrogate "
    "against his insurance after a claim. What should he require?",
    "He should require the subcontractor to add a Waiver of Subrogation "
    "endorsement to the subcontractor's policy. That endorsement gives up the "
    "subcontractor's carrier's right to recover damages from a third party "
    "after a loss, which is exactly the recovery action the general contractor "
    "wants blocked. Primary and non-contributory, additional insured status and "
    "a 10-day notice of cancellation all address different contractual "
    "concerns.",
    ["c0153", "c0150"], GL, "scenario"))

# ---------------------------------------------------------------- c0154
add(make(
    "A project manager wants the general contractor's coverage to extend to "
    "work performed even after the project is finished. What endorsement should "
    "he ask for?",
    "He should request Additional Insured for completed operations. An "
    "additional insured endorsement written for on-going operations responds "
    "while the work is in progress, so it is the completed operations version "
    "that carries the protection past project completion. A blanket additional "
    "insured endorsement addresses which parties get named, not the time period "
    "covered, and a waiver of subrogation addresses recovery rights.",
    ["c0154"], GL, "scenario"))

# ---------------------------------------------------------------- c0155
add(make(
    "How do I confirm the construction type on a home so I rate it correctly?",
    "You need to look at pictures of the home to be sure you are rating "
    "correctly, and check the property appraiser website to see whether the "
    "home is recorded as frame or masonry. The tax record matters especially "
    "for masonry veneer, where brick or stone is on all four sides but the "
    "structure underneath is frame.",
    ["c0155"], HO, "workflow"))

add(make(
    "What's the difference between masonry veneer and masonry construction?",
    "Masonry veneer means brick or stone veneer on all four sides with frame "
    "underneath, so you should check the tax record to see whether it is "
    "recorded as frame or masonry. True masonry means all four sides are "
    "concrete block. Frame construction covers stucco, vinyl and similar "
    "exteriors, and Hardiplank is listed as its own construction type.",
    ["c0155"], HO, "compare"))

# ---------------------------------------------------------------- c0159
add(make(
    "What does a homeowners policy protect, broadly speaking?",
    "Homeowners insurance covers the structure of the home and the insured's "
    "personal property, as well as the insured's personal legal responsibility, "
    "or liability, for injuries to others or damage to their property while "
    "they are on the insured's property. Those asset-protection coverages are "
    "one of the two main reasons to buy the policy; the other is that most "
    "mortgage lenders require it.",
    ["c0159"], HO, "definition"))

add(make(
    "What happens if a client lets their homeowners policy lapse while they "
    "still have a mortgage?",
    "The mortgage lender will likely have the home insured itself. Compared to "
    "a policy the client would buy on their own, that premium might be much "
    "higher and the coverage will be limited to damage to the structure of the "
    "home, so there is no personal property, liability or loss of use "
    "protection. The lender can require the client to pay that higher premium "
    "until they obtain their own homeowners insurance again. Most lenders also "
    "require being listed as the mortgagee on the policy for as long as the "
    "mortgage is outstanding.",
    ["c0159"], HO, "scenario"))

# ---------------------------------------------------------------- c0160
add(make(
    "What are the main coverages in a homeowners package policy?",
    "Most homeowners policies package together Dwelling, Other Structures, "
    "Personal Property, Loss of Use, Personal Liability and Medical Payments. "
    "Dwelling pays for damage to the house and structures attached to it, Other "
    "Structures pays for detached structures, Personal Property reimburses the "
    "value of possessions, Loss of Use pays some additional living expenses "
    "while the home is being repaired, Personal Liability covers financial loss "
    "if the insured is sued and found legally responsible for injury or damage "
    "to someone else, and Medical Payments pays medical bills for people hurt "
    "on the property or hurt by the insured's pets.",
    ["c0160"], HO, "definition"))

add(make(
    "Does the Dwelling coverage pick up the plumbing and wiring, or does that "
    "fall under Other Structures?",
    "Dwelling coverage picks it up. Dwelling pays for damage to the house and "
    "to structures attached to the house, including fixtures such as plumbing, "
    "electrical wiring, heating and permanently installed air-conditioning "
    "systems. Other Structures is for things not attached to the house, such as "
    "fences, tool sheds, freestanding garages and guest cottages.",
    ["c0160"], HO, "compare"))

add(make(
    "A client's daughter had her laptop stolen from her college dorm. Is that a "
    "homeowners claim?",
    "It can be, because Personal Property coverage reimburses the value of the "
    "insured's possessions damaged or lost even when they are not on the "
    "insured's property, including items at an off-site storage locker or with "
    "a child at college. As with any homeowners loss, it pays only if the loss "
    "was caused by a peril the policy covers, so the policy limits and covered "
    "perils still have to be reviewed.",
    ["c0160"], HO, "scenario"))

add(make(
    "What does 'peril' mean on a homeowners policy, and how do all-risk and "
    "named-peril policies differ?",
    "A peril is the insurance term for a specific risk or reason for a loss. "
    "Some policies cover all perils except ones specifically excluded, and at "
    "the other extreme are policies that cover only the perils named in the "
    "policy. The distinction decides every claim: if a home becomes unlivable "
    "due to an earthquake and the homeowners policy does not cover earthquakes, "
    "the policy will not pay loss of use either, because the loss was not "
    "caused by a covered peril.",
    ["c0160"], HO, "definition"))

# ---------------------------------------------------------------- c0161
add(make(
    "What is the Dwelling Fire Form and when is it used?",
    "The Dwelling Fire Form covers only the dwelling. It does not cover "
    "personal property, personal liability or medical payments, and it covers "
    "only a few perils. It is the type of policy a mortgage lender will buy for "
    "the borrower if a homeowners policy is allowed to lapse, and it is also "
    "used for vacation homes and when the owner cannot find other coverage.",
    ["c0161"], HO, "definition"))

add(make(
    "Why is the Special Form the one most clients end up with?",
    "The Special Form is the most popular of all homeowners forms because it "
    "insures property against all perils except those the policy specifically "
    "names as not covered, rather than only against a list of perils the policy "
    "names as covered. Flood and earthquake are perils commonly excluded from "
    "it, so breadth of coverage is not the same as unlimited coverage.",
    ["c0161"], HO, "compare"))

add(make(
    "When would you write the Modified Coverage Form instead of the Basic "
    "Form?",
    "The Modified Coverage Form is for older homes where the cost to rebuild is "
    "greater than the market value. It covers the same set of perils as the "
    "Basic Form, so the difference is in how the older home is valued rather "
    "than in which perils respond.",
    ["c0161"], HO, "compare"))

# ---------------------------------------------------------------- c0162
add(make(
    "Does a homeowners policy cover flood?",
    "No, homeowners policies do not cover flood damage. Depending on where the "
    "home is, the owner may qualify for flood insurance through the National "
    "Flood Insurance Program or through a private insurer. If the home is in a "
    "flood plain, the mortgage lender will usually require flood insurance to "
    "be purchased.",
    ["c0162"], HO, "exclusion"))

add(make(
    "The client's manufactured home sits on blocks, not a permanent "
    "foundation. What do we write?",
    "In most states you will buy a form of automobile insurance for a home that "
    "does not rest on blocks or a permanent foundation, and that insurance "
    "offers far less coverage than homeowners policies do. If the home sits on "
    "land used for farming or raising livestock, ask about a farmowners policy "
    "instead.",
    ["c0162"], HO, "scenario"))

add(make(
    "How much dwelling coverage should a homeowner carry, and what happens if "
    "it slips?",
    "The dwelling coverage should equal the full replacement cost of the home, "
    "which is not the same as market value; market value includes the price of "
    "the land and depends on the real estate market. The limit should be "
    "reviewed from time to time, because if it drops below 80% of the full "
    "replacement cost of the home, the insurance company may reduce the amount "
    "it will pay on a claim.",
    ["c0162"], HO, "numeric"))

add(make(
    "If the dwelling limit is $150,000 and personal property is 50% of "
    "dwelling, how much personal property coverage is there?",
    "The personal property limit would be $75,000, because the limits for other "
    "structures, personal property and loss of use are expressed as percentages "
    "of the dwelling limit. Always check the policy, since a particular "
    "contract's coverage limits might be based on percentages different from "
    "the typical ones.",
    ["c0162"], HO, "numeric"))

# ---------------------------------------------------------------- c0163
add(make(
    "What are the typical homeowners policy limits for other structures, "
    "personal property and loss of use?",
    "Typically Other Structures is 10% of the dwelling coverage limit, Personal "
    "Property is 50% of the dwelling limit and Loss of Use is 20% of the "
    "dwelling limit. The dwelling limit itself is chosen by the insured, as are "
    "the Personal Liability and Medical Payments limits.",
    ["c0163"], HO, "numeric"))

add(make(
    "How does the deductible work on a homeowners policy?",
    "The deductible is the money the insured has to pay out of pocket on a "
    "claim before the policy pays the loss. It applies to coverage for the home "
    "and personal property and is paid on each claim, not once per policy term. "
    "Higher deductibles mean lower premiums, so a policy with a $1,000 "
    "deductible will have a lower premium than the same policy with a $500 "
    "deductible, but the insured has to be able to afford the deductible when a "
    "loss happens. In some locations there are also catastrophe deductibles, "
    "which are expressed as a percentage instead of a dollar amount.",
    ["c0163"], HO, "numeric"))

add(make(
    "Replacement cost or actual cash value - what's the difference for a "
    "homeowner?",
    "Replacement cost is the cost to rebuild the home or repair damages using "
    "materials of similar kind and quality. Actual cash value is the value of "
    "the home considering its age and wear and tear; it pays the insured for "
    "the loss but often does not pay enough to fully repair or replace the "
    "damage. The insured can choose either basis for the home and its "
    "contents.",
    ["c0163"], HO, "compare"))

# ---------------------------------------------------------------- c0164
add(make(
    "What does a scheduled personal property endorsement do?",
    "A scheduled personal property endorsement, also called a personal article "
    "floater, covers jewelry, furs, stamps, coins, guns, computers, antiques "
    "and other items whose value might be greater than the normal limits in the "
    "homeowners policy. It is one of the optional coverages an insured adds "
    "when the standard package would not pay enough for a specific item.",
    ["c0164"], HO, "endorsement"))

add(make(
    "What is an ordinance or law endorsement for?",
    "An ordinance or law endorsement pays the extra expense to rebuild a home "
    "in compliance with building codes and other ordinances or laws that did "
    "not exist when the home was originally built. Without it, the cost of "
    "bringing a rebuilt home up to current code is an uncovered gap between the "
    "loss and what the policy pays.",
    ["c0164"], HO, "endorsement"))

add(make(
    "How do guaranteed replacement cost, personal property replacement cost and "
    "inflation guard differ?",
    "Guaranteed replacement cost coverage pays to completely rebuild the home, "
    "while a personal property replacement cost endorsement pays to replace the "
    "insured's personal property rather than the structure. An inflation guard "
    "endorsement does something different again: it raises the dwelling "
    "coverage limit annually in line with inflation, so the limit does not fall "
    "behind rebuilding costs. Personal umbrella liability insurance is the "
    "separate option for increasing liability coverage above the level "
    "available in the homeowners policy.",
    ["c0164"], HO, "compare"))

add(make(
    "A client had sewer backup in the basement and there's mold. Would a "
    "standard homeowners policy pick that up?",
    "Most homeowners policies offer limited or no coverage for mold damage or "
    "for damage caused by sewer or drain backups and sump pump overflow, so a "
    "standard policy would likely leave the client exposed. The insured might "
    "be able to buy endorsements covering those events. Along the same lines, "
    "flood is written through the National Flood Insurance Program or some "
    "insurance companies, earthquake is sold as a separate policy or an "
    "endorsement, and while most states' homeowners policies cover windstorm "
    "and hail, policies in coastal areas often exclude it and a separate policy "
    "is needed.",
    ["c0164"], HO, "exclusion"))

# ---------------------------------------------------------------- c0165
add(make(
    "The client watches kids at home. Does the homeowners policy cover that?",
    "It depends on whether she is paid. Most homeowners policies provide a "
    "limited amount of liability coverage if the insured cares for a friend's "
    "children and is not paid. If the insured is paid to provide daycare in the "
    "home, she must buy more insurance to cover the related liability, because "
    "homeowners insurance is not designed to cover most business uses of a "
    "home.",
    ["c0165"], HO, "scenario"))

add(make(
    "Is a laptop used for work covered under the homeowners policy?",
    "Often yes. A home computer or laptop used for business purposes is "
    "frequently covered, and the laptop might be covered even when it is lost, "
    "damaged or stolen away from the home. The policy limits are the thing to "
    "check, since homeowners insurance is not designed to cover most business "
    "uses of a home and may only cover the item partially.",
    ["c0165"], HO, "scenario"))

add(make(
    "What is private mortgage insurance and who does it protect?",
    "Private mortgage insurance (PMI) protects the lender if the borrower "
    "defaults on the mortgage, not the borrower. Lenders usually require it if "
    "the down payment is less than 20% of the home's purchase price, and the "
    "PMI premium is often included in the monthly mortgage payment.",
    ["c0165"], HO, "definition"))

add(make(
    "How is title insurance different from a home warranty?",
    "Title insurance protects the buyer and the lender against monetary loss "
    "due to errors in the title, and it is usually paid as a one-time fee when "
    "the home is purchased. A home warranty is not title protection at all: it "
    "covers the mechanical breakdown of individual parts of a home, such as the "
    "electrical and plumbing systems. A warranty does not cover the home's "
    "structure, may or may not cover appliances, ends at a specific point in "
    "time such as one year, and carries exclusions and limitations. Home "
    "warranties also might not be regulated as insurance in a given state.",
    ["c0165"], HO, "compare"))

# ---------------------------------------------------------------- c0166
add(make(
    "Which characteristics of the home itself drive the homeowners premium?",
    "The cost to rebuild the home, which is not the same as the purchase price "
    "because the purchase price includes the land; whether the home is made of "
    "brick or wood; the distance from the home to a water source or fire "
    "department and the quality of the community's fire protection services; "
    "the age and condition of the home; and the claims history of the home and "
    "of homes in the area. An insurance agent may help estimate replacement "
    "cost using information about the home and its contents.",
    ["c0166"], HO, "definition"))

add(make(
    "Does brick construction rate better than frame on a homeowners policy?",
    "Yes. The premium usually is lower for homes that are primarily brick or "
    "masonry than for wood frame homes. Construction is one of several home "
    "characteristics that affect the premium, alongside the cost to rebuild, "
    "the age and condition of the home, the distance to a water source or fire "
    "department, and the claims history of the home and the area.",
    ["c0166"], HO, "compare"))

add(make(
    "Why does the agent ask for a Social Security number when quoting "
    "homeowners?",
    "The agent might ask for it to access the applicant's credit report. In "
    "many states, insurers use credit history as a factor to decide whether to "
    "sell insurance at all and what price to charge. Credit history sits "
    "alongside the insured's other choices and characteristics that affect "
    "premium, such as the coverages and deductible chosen, insuring home and "
    "autos with the same company, the length of time with the current insurer, "
    "and the history of filing claims for water damage, fire, theft or "
    "liability on homes previously owned.",
    ["c0166", "c0167"], HO, "workflow"))

# ---------------------------------------------------------------- c0167
add(make(
    "Which protection devices in a home earn a homeowners discount?",
    "Smoke detectors, a burglar alarm, a sprinkler system, deadbolts on doors "
    "and security devices for windows are the protection devices listed, and "
    "many insurers offer a discount if the home has any of these.",
    ["c0167"], HO, "definition"))

add(make(
    "What features of a home or household make it harder to place or rate?",
    "Having a wood furnace or wood stove, having a swimming pool, trampoline or "
    "playscape that could cause injuries, the types of pets owned, and "
    "operating a business from the home are all characteristics that bear on "
    "the premium. Pets matter beyond price as well: some insurers will not "
    "insure a household that owns certain breeds of dogs.",
    ["c0167"], HO, "scenario"))

add(make(
    "What's the difference between an independent agent, an exclusive agent and "
    "direct market sales?",
    "Insurance companies use one of three methods to sell their products. "
    "Independent agents represent several companies and can give a client "
    "several quotes. Exclusive agents only sell the products of one insurance "
    "company. Direct market sales happen over the Internet or by mail or "
    "telephone with no agent in between.",
    ["c0167"], HO, "compare"))

add(make(
    "What is a complaint index and what does it tell you about a carrier?",
    "A complaint index measures how many complaints a state insurance "
    "department receives about a company relative to the size of that company. "
    "It is a way to gauge how well an insurer serves its customers, which "
    "matters most at claim time, and many state insurance departments post "
    "complaint index information on their websites.",
    ["c0167", "c0168"], HO, "definition"))

# ---------------------------------------------------------------- c0168
add(make(
    "How do I check whether a carrier is financially sound?",
    "You can check the financial health of an insurance company by using "
    "ratings from independent ratings agencies such as Standard and Poor's, "
    "A.M. Best and Moody's. Financial strength is a separate question from "
    "service quality, which is better gauged from a complaint index published "
    "by a state insurance department.",
    ["c0168"], HO, "workflow"))

add(make(
    "Someone is selling policies but I can't confirm they're licensed. What's "
    "the risk?",
    "It is illegal for unlicensed insurers or agents to sell insurance, and a "
    "business card is not proof that an agent is licensed. If a consumer does "
    "business with an unlicensed agent or company, that party might not pay "
    "claims or refund premiums if the policy is cancelled. If an unlicensed "
    "agent or company makes contact, the state insurance department should be "
    "notified immediately so it can investigate, which may protect someone else "
    "from being victimized.",
    ["c0168"], HO, "workflow"))

add(make(
    "How should a client gather homeowners quotes so the comparison is "
    "meaningful?",
    "They should first decide what coverages and policy limits they need, "
    "including knowing how much it would cost to rebuild the home, which an "
    "agent or a contractor may be able to help estimate. When getting quotes it "
    "is crucial to ask for the same coverages and limits and to give the same "
    "information to each agent or company. To give an accurate quote, the agent "
    "or company will usually ask for a description of the house, such as where "
    "it is located, its square footage, when it was built and the type of "
    "construction, and may ask about items that increase insurance needs such "
    "as pets and expensive possessions.",
    ["c0168"], HO, "workflow"))

# ---------------------------------------------------------------- c0169
add(make(
    "What homeowners discounts are worth asking a carrier about?",
    "Some insurers offer a discount for buying auto insurance from them as "
    "well, or for disaster-proofing the home, for example by adding storm "
    "shutters, updating the home's electrical or plumbing systems, getting a "
    "new roof or adding home security devices such as a burglar alarm. It is "
    "also worth finding out how much the premium changes at different "
    "deductibles, and getting rate quotes and key information in writing.",
    ["c0169"], HO, "workflow"))

add(make(
    "Flood and earthquake - are those in the homeowners policy or do we have to "
    "write them separately?",
    "Neither is covered by the homeowners policy, so coverage for them has to "
    "be arranged separately. Along the same lines, it is worth establishing up "
    "front what types of water damage are not covered and whether mold damage "
    "is covered, since those are the gaps that surface at claim time.",
    ["c0169"], HO, "exclusion"))

# ---------------------------------------------------------------- c0170
add(make(
    "The client never received their homeowners policy. How long do they wait "
    "and who do they call?",
    "A buyer receives an actual policy, not a photocopy, and if it has not "
    "arrived within 30 days they should contact the insurance company rather "
    "than the agent. If they need the company's toll-free number, the state "
    "insurance department can supply it. The policy should then be kept "
    "somewhere safe, and the insured should know the name of the insurer.",
    ["c0170"], HO, "workflow"))

add(make(
    "Is there a grace period for paying the homeowners premium?",
    "Generally no. Most insurers do not offer a grace period for paying the "
    "premium, so the due date is the due date. The insured should also keep a "
    "file of all paperwork completed online or received and signed, including "
    "the policy, correspondence, copies of advertisements, premium payment "
    "receipts, notes of conversations and any claims submitted.",
    ["c0170"], HO, "workflow"))

add(make(
    "How should a homeowner build a household inventory?",
    "Go through each room, writing down and taking pictures or videos of "
    "everything in it, and inventory everything including valuable items such "
    "as antiques, electronics, jewelry, collectibles and guns. Store the "
    "inventory in a secure place at another location, such as a workplace, a "
    "safe deposit box, a relative's house or online. Review and update it "
    "annually, and also whenever new items are bought, and keep receipts with "
    "the inventory for all repairs and new purchases as proof if a claim is "
    "filed.",
    ["c0170"], HO, "workflow"))

# ---------------------------------------------------------------- c0171
add(make(
    "The client's porch railings rotted out. Will the homeowners policy pay to "
    "replace them?",
    "No. A homeowners policy is not a maintenance contract; it insures against "
    "damage from perils such as fire, wind and hail, and it does not pay to "
    "repair items that simply wear out, with rotted porch railings given as the "
    "example. The homeowner is responsible for the upkeep of the home, such as "
    "repairing a roof when it begins to leak or cleaning the chimney flue so it "
    "does not catch fire.",
    ["c0171"], HO, "exclusion"))

add(make(
    "What is CLUE and why does it matter when a client files a claim?",
    "CLUE is the Comprehensive Loss Underwriting Exchange, one of the private "
    "nationwide claim databases that most insurance companies report homeowners "
    "claims to. Insurance companies use these databases to see the claims an "
    "applicant has submitted in the past, which is why how often a client files "
    "and what types of claims they file often affect the premium and whether "
    "the insurer will renew the policy.",
    ["c0171"], HO, "definition"))

add(make(
    "The repair estimate is barely above the deductible. Should the client file "
    "the claim?",
    "They may want to pay for the repairs without filing a claim. How often a "
    "client files claims and the types of claims filed often affect the premium "
    "and whether the insurer will renew the policy, so when the cost to repair "
    "the damage is not much more than the deductible the claim may cost more in "
    "the long run than it pays. Reading the policy is the starting point, since "
    "it is the guide to which losses may or may not be covered.",
    ["c0171"], HO, "scenario"))

add(make(
    "What does a homeowner have to do once a loss happens?",
    "Contact the insurance agent or company as soon as possible and ask what "
    "forms or documents will be needed to support the claim. The insured is "
    "also required to protect the home from further damage, which might mean "
    "boarding it up or cleaning up water from a backed-up drain. The insurance "
    "company will then assign a claims adjuster, who may be an employee of the "
    "company or an independent contractor, to assess the damages and determine "
    "the payment; the insured should cooperate with the adjuster's "
    "investigation and will probably meet the adjuster at the house for an "
    "inspection.",
    ["c0171"], HO, "workflow"))

# ---------------------------------------------------------------- c0172
add(make(
    "The client and the adjuster can't agree on what the claim is worth. What "
    "are the options?",
    "First try to resolve it directly with the insurer, and do not feel rushed "
    "into agreeing to something the client is not comfortable with; it can help "
    "to have the client's contractor meet with them and the insurance adjuster. "
    "If they still disagree about the value of the claim, check the policy for "
    "an appraisal clause. Hiring an attorney or a public adjuster is another "
    "option, and the state insurance department has consumer services personnel "
    "who can help work with the insurer to resolve disagreements.",
    ["c0172"], HO, "workflow"))

add(make(
    "What is a public adjuster?",
    "A public adjuster is a freelance adjuster who charges the insured a fee. "
    "They are not attorneys and not government employees. Not all states allow "
    "public adjusters, and the states that do require them to be licensed and "
    "to follow certain guidelines, so questions about using one should go to "
    "the state insurance department.",
    ["c0172"], HO, "definition"))

add(make(
    "What's the difference between a policy being cancelled and being "
    "non-renewed?",
    "Cancellation means either the insured or the insurance company stops the "
    "coverage before the policy's normal expiration date, which is usually 12 "
    "months after the policy starts. Non-renewal means the company refuses to "
    "renew the policy after it expires, and insurance companies generally have "
    "the right not to renew. The insured can always cancel for any reason and "
    "may also choose not to renew, and in either case the company may refund a "
    "portion of the premium on a cancellation.",
    ["c0172", "c0173"], HO, "compare"))

# ---------------------------------------------------------------- c0173
add(make(
    "Can the carrier cancel a brand-new homeowners policy, and how much notice "
    "is required?",
    "When someone is a new policyholder there is a limited period, typically 60 "
    "days, in which the insurance company can cancel the policy for any reason. "
    "After that it can only cancel for non-payment of premium, if the insured "
    "lied on the application, or if the risk has changed substantially. If the "
    "company cancels it must give notice, and the number of days varies by "
    "state. On a non-renewal the company must also give notice, typically 30 "
    "days before the renewal date, though that too varies by state.",
    ["c0172", "c0173"], HO, "numeric"))

add(make(
    "A client can't find anyone to write their home. What's left?",
    "Contact the state insurance department to see whether the state has a FAIR "
    "Plan, a wind pool, another residual market mechanism, or a market "
    "assistance program available. The state insurance department website is "
    "also the place to find consumer rights information, premium comparisons "
    "and complaint handling information.",
    ["c0173"], HO, "workflow"))

# ---------------------------------------------------------------- c0174
add(make(
    "What is professional liability insurance?",
    "Professional Liability, also known as Errors and Omissions (E&O) "
    "insurance, is coverage that protects professionals and businesses from "
    "claims of negligence, errors, omissions or malpractice committed in the "
    "course of their professional duties. It is the policy that responds when "
    "the allegation is about how the insured performed their professional work, "
    "rather than about bodily injury or property damage in the general sense.",
    ["c0174"], PL, "definition"))

add(make(
    "What does an E&O policy actually pay for when a client sues?",
    "It provides financial protection against the damages and the legal costs "
    "associated with claims made by clients or third parties who have suffered "
    "harm or financial loss due to the professional's alleged failure to "
    "perform or deliver services to the expected standard of care. So both the "
    "cost of defending the allegation and the damages flowing from it sit "
    "within the coverage, and the triggering allegation is a shortfall against "
    "the expected standard of care.",
    ["c0174"], PL, "definition"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

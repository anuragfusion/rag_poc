"""Wave 09: Professional Liability, Personal Auto, Commercial Property (c0200-c0224).

Sources: "PL- Training - Part 1 and Part 2" (servicing, claims reporting by
policy form, final audits), the NAIC "A Consumer's Guide to Auto Insurance",
and "Property - Training Part 1 and Part 2".

Chunks c0208, c0209, c0210 and c0211 are skipped: NAIC front matter, the
publications catalog, the copyright page and the table of contents, with no
insurance substance. The Personal Auto material is a consumer guide; pairs
here are written to teach the underlying coverage and rating mechanics rather
than the brochure's "ask your agent" framing. State-variable notice periods
are described as varying by state rather than stated as fixed day counts.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make  # noqa: E402

WAVE = "09"
PL = "Professional Liability"
PA = "Personal Auto"
CP = "Commercial Property"
R = []
add = R.append

# ---------------------------------------------------------------- c0200
add(make(
    "Which ACORD form is used for proof of Professional Liability insurance?",
    "Proof of insurance for Professional Liability is always issued on the "
    "ACORD 25 form. Because Professional Liability/E&O (errors and omissions) "
    "is considered a specialty coverage, most agency management systems will "
    "not populate the coverage from the ACORD application onto the certificate "
    "of liability automatically, so you will likely have to type it into the "
    "blank space left for specialty coverages at the bottom of the "
    "certificate.",
    ["c0200"], PL, "form"))

add(make(
    "I'm issuing a COI for an E&O policy and the system won't pull the coverage through. What do I have to type in manually?",
    "You type the line of business \"Professional Liability\" into the blank "
    "field below the other coverages listed, the insurer letter (A, B, C, D, E "
    "or F) that matches the carrier underwriting company in the upper "
    "right-hand corner, the policy number with its effective and expiration "
    "dates, and the per claim and aggregate limits for all coverages. This "
    "manual entry is expected because specialty coverages like Professional "
    "Liability generally do not map from the ACORD form onto the certificate "
    "of liability in the agency management system.",
    ["c0200"], PL, "workflow"))

add(make(
    "On an ACORD 25 for Professional Liability, what address and insurer name should go on the certificate?",
    "The location address field is not the mailing address; it should evidence "
    "the location to which coverage applies. For the insurer information, use "
    "the underwriting company rather than the parent name of the carrier, and "
    "the NAIC number entered must match that underwriting company. The "
    "certificate also needs the producer/agent information, the named insured, "
    "the certificate holder name and address, any special waiver or additional "
    "insured wording in the Description of Operations box, and the electronic "
    "signature of a licensed producer.",
    ["c0200"], PL, "form"))

# ---------------------------------------------------------------- c0201
add(make(
    "What is an endorsement, and how common are mid-term endorsements on a Professional Liability policy?",
    "An endorsement is a written document issued by the insurance carrier that "
    "modifies or adds specific terms, coverages or conditions to the original "
    "policy. On Professional Liability policies it is rare that a mid-term "
    "endorsement will be issued. The examples that do come up are things like a "
    "change to the client's mailing or location address, or adding another "
    "exposure for coverage if the client changes their operations during the "
    "year.",
    ["c0201"], PL, "endorsement"))

add(make(
    "Walk me through processing an endorsement request on a PL policy.",
    "Start by receiving the request for changes from the client, then email the "
    "endorsement request to the underwriter including the effective date of the "
    "change and a specific description of what is needed. Follow up with the "
    "carrier on the status if the endorsement is not received within 30 days or "
    "is not available on the carrier portal. When it arrives, check the "
    "endorsement for accuracy, update the agency management system with the "
    "changes including any necessary billing, and send the endorsement to the "
    "client with an explanation of what changed, including premium changes and "
    "the agency invoice if applicable.",
    ["c0201"], PL, "workflow"))

add(make(
    "How far ahead of expiration should the Professional Liability renewal process start, and what is the first step?",
    "The renewal process for Professional Liability policies should be started "
    "within 60 to 90 days of policy expiration. The first step is to obtain and "
    "evaluate five years of loss history, if available or applicable, and if "
    "there are any open claims you reach out to the adjuster for status so that "
    "information can be given to underwriters during marketing. You then review "
    "and obtain updates from the client on the primary rating exposures, such as "
    "estimated sales or payroll for the upcoming year, and confirm whether the "
    "professional services being provided have changed.",
    ["c0201", "c0202"], PL, "numeric"))

# ---------------------------------------------------------------- c0202
add(make(
    "At renewal on a claims-made PL policy, is there anything extra I need to discuss with the client?",
    "Yes. If the policy is on a claims-made form, you should discuss with the "
    "client whether any incidents occurred during the year that could possibly "
    "turn into a claim in the future, and if so those should be reported to the "
    "carrier prior to expiration. Beyond that, you prepare the required ACORD "
    "and supplemental applications with updated exposure information, send the "
    "renewal submission with applications and loss runs to the underwriter to "
    "begin negotiating terms, and then present and discuss the renewal terms "
    "with the client. The submission step also helps determine whether further "
    "marketing is required.",
    ["c0202"], PL, "workflow"))

add(make(
    "What special servicing duties can a Professional Liability policy carry?",
    "Depending on the policy form, Professional Liability policies can carry "
    "incident reporting and tracking, claims reporting, and final audit "
    "processing. Claims reporting is broken out by policy form: occurrence form, "
    "claims made and reported form, and claims made incident sensitive form, "
    "because the form determines which policy year a claim is filed under.",
    ["c0202"], PL, "definition"))

add(make(
    "Why does incident reporting matter so much on a claims-made policy?",
    "On a claims-made form the insured should be instructed to report any "
    "incident during the policy term that they feel could carry potential to "
    "become a formal claim later, because reporting an incident is a trigger "
    "for coverage and will determine which policy year the claim is filed "
    "under. Without that report, the client can lose the ability to tie a later "
    "claim back to the term in which the incident actually arose.",
    ["c0202"], PL, "scenario"))

# ---------------------------------------------------------------- c0203
add(make(
    "How should the agency record a reported incident in the agency management system so it isn't mistaken for a claim?",
    "Set up a \"claim\" record inside the agency management system with the "
    "details of the incident and a note in the description stating \"Incident "
    "Only\". Save the claim status as \"Closed\" immediately with $0 paid so it "
    "is not confused with a formal claim. It can be re-opened later if the "
    "incident develops into a formal claim, and in the meantime it serves as an "
    "easy reference for identifying previously reported incidents for that "
    "client.",
    ["c0203"], PL, "workflow"))

add(make(
    "Who reports a Professional Liability claim, and what is the agent's main duty once it comes in?",
    "Professional Liability claims are normally reported by the insured to the "
    "agent first; the agent then reports to the insurance carrier and begins "
    "facilitating the claims process. The agent's important duty is to ensure "
    "the claim is filed under the proper policy term, which varies depending on "
    "whether the policy was issued as an occurrence form, claims-made and "
    "reported, or claims-made incident sensitive.",
    ["c0203"], PL, "workflow"))

# ---------------------------------------------------------------- c0204
add(make(
    "Under an occurrence form, which policy year does a Professional Liability claim get filed under?",
    "Under an occurrence form the claim is reported under the policy year in "
    "which the incident or wrongful act first occurred, regardless of when the "
    "formal claim is filed and received. In the training example, an agent "
    "bound General Liability for a client in 2022 but failed to carry over the "
    "Employee Benefits Liability coverage that existed on the prior policy; the "
    "resulting E&O claim is filed under the agent's policy in force during 2022, "
    "because that is when the wrongful act first occurred, even though the "
    "employee's claim and the denial came later.",
    ["c0203", "c0204"], PL, "scenario"))

add(make(
    "How does a claims-made and reported form decide which policy year responds?",
    "Under a claims-made and reported form the claim is reported under the "
    "policy year in which the formal written claim is first made and received by "
    "the client. The carrier will provide coverage for that claim provided the "
    "incident or wrongful act occurred during the policy period or after the "
    "retroactive date shown on the policy declarations.",
    ["c0204"], PL, "definition"))

# ---------------------------------------------------------------- c0205
add(make(
    "A contractor built a deck in August 2021, the homeowner sued in May 2023, and the contractor's claims-made and reported policy runs January 1, 2023 to January 1, 2024 with a retroactive date of January 1, 2020. Which term does the claim go under?",
    "The claim is reported under the current term, January 1, 2023 to January 1, "
    "2024, because on a claims-made and reported form the controlling date is "
    "when the formal written claim was first made and received, which was May of "
    "2023. The August 2021 workmanship is still covered because it falls after "
    "the retroactive date of January 1, 2020 shown on the policy, so coverage "
    "will likely be accepted and approved by the carrier.",
    ["c0204", "c0205"], PL, "scenario"))

add(make(
    "What makes a claims-made incident sensitive form different from a plain claims-made form?",
    "On a claims-made incident sensitive form the claim is reported under the "
    "policy year in which the incident was first reported to the carrier, rather "
    "than the year the formal claim arrives. If no incident was reported, the "
    "claim falls back to the policy term in which the formal written claim is "
    "first made, provided the incident or wrongful act occurred during the "
    "policy period or after the retroactive date shown on the declarations.",
    ["c0205"], PL, "compare"))

# ---------------------------------------------------------------- c0206
add(make(
    "A nursing home resident fell in October 2021 and the facility reported it to the carrier in November 2021. The family sued in February 2023 and the facility's claims-made incident sensitive policy runs January 1, 2023 to January 1, 2024. Which policy term defends the claim?",
    "The claim is reported and defended under the January 1, 2021 to January 1, "
    "2022 term, because on an incident sensitive form the controlling date is "
    "when the incident was first reported to the carrier, which was November of "
    "2021. When the agent received the claim in February of 2023 the correct step "
    "was to look back and check whether an incident had been reported at the time "
    "of the October 2021 fall or before that policy's expiration on January 1, "
    "2022, and in this case it had been.",
    ["c0205", "c0206"], PL, "scenario"))

add(make(
    "Why would a carrier final audit a Professional Liability policy, and what documents get requested?",
    "A carrier may perform a final audit on Professional Liability policies that "
    "are rated off sales or payroll, to confirm that the estimates the insured "
    "gave at the start of the policy accurately reflect the actual exposure. The "
    "audit request is a written notice mailed or emailed to both the insured and "
    "the agency listing the documentation needed to confirm revenue or payroll "
    "for the expired term; examples given are general ledgers, profit and loss "
    "statements, or payroll reports. The agency then requests the information "
    "from the insured and completes the audit with the carrier by email to the "
    "auditor or online through a carrier portal.",
    ["c0206"], PL, "workflow"))

# ---------------------------------------------------------------- c0207
add(make(
    "What happens to the premium after a final audit comes back?",
    "Once the actual sales or payroll figures have been processed, the carrier "
    "issues a final audit endorsement adjusting the premium to reflect any change "
    "from the original estimated numbers used when the policy was written. If the "
    "actual exposures are more than originally estimated, an additional premium is "
    "due from the client; if they are less than estimated, a return premium is "
    "issued to the client.",
    ["c0206", "c0207"], PL, "scenario"))

# ---------------------------------------------------------------- c0212
add(make(
    "Why does someone actually need auto insurance beyond it being the law?",
    "There are three main reasons. First, to comply with state laws, since most "
    "states have auto insurance requirements and driving without insurance can "
    "mean a fine and an impounded vehicle. Second, to satisfy a lender, because "
    "most lenders require insurance to protect their interest in the car. Third, "
    "to protect assets, since the policy provides bodily injury and property "
    "damage liability coverage for accidents you cause and will pay the cost of "
    "an attorney if you are sued.",
    ["c0211", "c0212"], PA, "definition"))

add(make(
    "What happens if a financed car's insurance lapses?",
    "If the insurance lapses, the lender will likely have the car insured "
    "itself. That coverage is typically much less than what the borrower would "
    "buy on their own and the premium may be much higher, and the lender can "
    "require the borrower to pay that higher premium until they get their own "
    "auto insurance in place.",
    ["c0212"], PA, "scenario"))

add(make(
    "What is the difference between bodily injury liability and property damage liability on an auto policy?",
    "Bodily injury liability applies to injuries that you cause to someone else, "
    "and it also covers you and the family members listed on the policy when "
    "driving someone else's car with their permission. Property damage liability "
    "pays for damage you cause to someone else's car or to objects and "
    "structures your car hits. Both are the coverages required by state law, and "
    "each coverage in an auto policy is usually priced separately.",
    ["c0212"], PA, "compare"))

add(make(
    "Are the state-required minimum auto limits enough?",
    "No. The state-required minimum coverages are usually not enough to fully "
    "protect you and your assets if you cause a serious accident. Liability "
    "insurance also pays the cost of an attorney to defend you if you are sued, "
    "and the policy may additionally cover accident-related repairs to your own "
    "insured car as well as your accident-related medical bills and lost wages.",
    ["c0212"], PA, "definition"))

# ---------------------------------------------------------------- c0213
add(make(
    "What is the difference between uninsured motorist and underinsured motorist coverage?",
    "Uninsured motorist coverage reimburses you if an uninsured driver or a "
    "hit-and-run driver hits you. Underinsured motorist coverage pays when an "
    "at-fault driver does have insurance but not enough to fully pay for your "
    "loss. Both are in the category of coverages required by law in some states "
    "rather than all.",
    ["c0213"], PA, "compare"))

add(make(
    "What does PIP cover that medical payments coverage might not?",
    "Medical payments and Personal Injury Protection (PIP) both pay for treating "
    "injuries to you and your passengers. PIP, which is available in \"no-fault\" "
    "states, can also cover lost wages and funeral costs.",
    ["c0213"], PA, "definition"))

add(make(
    "If I live in a no-fault state and someone rear-ends me, whose insurance pays?",
    "In a no-fault state your own insurance company pays for injuries to you and "
    "your passengers regardless of who is at fault. Most no-fault states also "
    "let you sue the at-fault driver if you have serious injuries. For damage to "
    "your vehicle, though, you still must file a claim with the at-fault driver's "
    "insurance company to be paid.",
    ["c0213"], PA, "scenario"))

add(make(
    "Collision or comprehensive — which one pays when a deer runs into my car?",
    "Comprehensive responds, because it reimburses you for damage to your car "
    "that is not caused by a collision, and hitting animals is specifically "
    "included along with theft, hail, windstorm, flood and fire. Collision pays "
    "for damage from a collision with another car, an object or a pothole, or "
    "from flipping over. Both are the coverages a lender requires if you have an "
    "auto loan.",
    ["c0213"], PA, "compare"))

add(make(
    "Does comprehensive coverage handle a cracked windshield?",
    "Yes. Comprehensive coverage will reimburse you if your windshield is "
    "pitted, cracked or damaged, and some companies will not charge you a "
    "deductible for windshield repairs.",
    ["c0213"], PA, "scenario"))

# ---------------------------------------------------------------- c0214
add(make(
    "What does a standard auto policy not cover?",
    "Most auto policies do not cover equipment that is not permanently installed "
    "in the car, including stereos, CD players, navigation systems and cell "
    "phones, and they do not cover maintenance for the car. Auto insurance also "
    "does not pay off your loan when the car is damaged and its market value is "
    "less than what you owe, which is the gap that guaranteed auto protection "
    "(GAP) insurance offered by auto dealers and lenders is meant to fill.",
    ["c0214"], PA, "exclusion"))

add(make(
    "My client is driving to Canada and then down to Mexico. Does their auto policy follow them?",
    "Their auto insurance will cover them driving into Canada, but it will not "
    "serve for Mexico — they will need to buy Mexican auto insurance for that "
    "leg. They should also ask their insurer about any other requirements.",
    ["c0214"], PA, "scenario"))

add(make(
    "Which vehicles need their own policy rather than being added to a personal auto policy?",
    "A separate insurance policy will likely be needed for motorcycles, "
    "all-terrain vehicles (ATVs), off-road vehicles, RVs and commercial "
    "vehicles.",
    ["c0214"], PA, "exclusion"))

add(make(
    "Why do two carriers quote such different premiums for the same auto coverage?",
    "Many factors affect the premium, and one of them is simply which insurance "
    "company you choose. Different insurance companies use different methods to "
    "rate their risk of insuring you, so they charge different premiums for "
    "similar coverage. That is the reason comparing quotes on identical "
    "coverages and limits is worth doing.",
    ["c0214"], PA, "definition"))

# ---------------------------------------------------------------- c0215
add(make(
    "What is a credit-based insurance score and how does it affect an auto premium?",
    "Most insurers use the information in your credit report to calculate a "
    "credit-based insurance score, which is different from other credit scores. "
    "Those with better scores often pay lower premiums. Some states restrict the "
    "ways insurers can use credit-based insurance scores and several states ban "
    "their use, and if a hardship has hurt your credit history you can ask the "
    "insurer whether it will consider a life event exception.",
    ["c0214", "c0215"], PA, "definition"))

add(make(
    "Which driver characteristics push an auto premium up?",
    "People under 25, males, single people and families with young drivers in "
    "the household tend to have more accidents and therefore pay higher "
    "premiums, and accident rates and premiums also tend to increase for people "
    "over age 65. Insurance companies can base premiums on all insured drivers "
    "in the household, including those not related by blood, such as roommates. "
    "The driving record of the applicant and of everyone else covered by the "
    "policy during the last three to five years is also a rating factor.",
    ["c0214", "c0215"], PA, "numeric"))

add(make(
    "How does the vehicle itself affect what a client pays?",
    "Generally the premium is higher, particularly for comprehensive and "
    "collision, if the vehicle is newer or more expensive. Sports cars and "
    "high-performance vehicles cost more to insure because they are involved in "
    "more accidents and thefts and cost more to repair. A large SUV or truck can "
    "cause more serious damage in an accident, so it can cost more for liability "
    "coverage.",
    ["c0215"], PA, "scenario"))

add(make(
    "Does it matter for rating whether a client had prior auto coverage?",
    "Yes. Most insurance companies will charge more if the applicant does not "
    "have auto insurance at the time they apply for coverage, and some also "
    "charge more if the applicant currently carries only the state-required "
    "minimum amounts of coverage. Where the client lives also matters, since "
    "urban areas usually have more accidents and auto thefts than rural areas, as "
    "does vehicle use including annual mileage.",
    ["c0215"], PA, "scenario"))

# ---------------------------------------------------------------- c0216
add(make(
    "What is CLUE and what does an insurer use it for?",
    "CLUE stands for the Comprehensive Loss Underwriting Exchange, one of the "
    "private nationwide claim databases that most insurance companies report "
    "auto claims to. Insurance companies use these databases to see the claims "
    "an applicant has submitted in the past. Consumers have a right to a free "
    "copy of their CLUE report.",
    ["c0215", "c0216"], PA, "definition"))

add(make(
    "How does raising the deductible change the premium?",
    "A deductible is the amount you have to pay out of pocket on a claim before "
    "the policy pays the loss, and higher policy deductibles mean lower policy "
    "premiums. A policy with a $1,000 deductible has a lower premium than the "
    "same policy with a $500 deductible. Raising the deductible is a good way to "
    "save money and to submit fewer claims, but the client has to be sure they "
    "can actually afford that deductible when a loss happens.",
    ["c0216"], PA, "numeric"))

add(make(
    "What auto discounts should I be asking the carrier about?",
    "Ask whether there is a discount for insuring the auto and the home with the "
    "same insurance company, for insuring multiple vehicles with the same "
    "company, for protection devices such as airbags, anti-lock brakes and "
    "anti-theft devices, for taking a defensive driving course, particularly if "
    "the driver is 55 or older, and for being a member of an organization or "
    "working for certain employers.",
    ["c0216"], PA, "workflow"))

# ---------------------------------------------------------------- c0217
add(make(
    "What is the difference between an independent agent, an exclusive agent and direct market sales?",
    "Insurance companies use one of three methods to sell their products. "
    "Independent agents represent several companies and can give you several "
    "quotes. Exclusive agents only sell the products of one insurance company. "
    "Direct market sales are done over the Internet or by mail or telephone. In "
    "each case it is usually the insurer, not the customer, who pays the agent, "
    "often a percentage of the premium as commission, and a salaried agent may "
    "receive bonuses for sales.",
    ["c0216", "c0217"], PA, "compare"))

add(make(
    "What is a complaint index and where do I find one?",
    "A complaint index measures how many complaints the state insurance "
    "department receives about an insurer relative to the size of the company, "
    "so it gives a sense of how well that insurer serves its customers. Many "
    "state insurance departments post complaint indexes on their websites. This "
    "matters because not all insurance companies provide the same level of "
    "claims service even at the same price.",
    ["c0217"], PA, "definition"))

add(make(
    "How do I check that an agent is licensed and that the carrier is financially sound?",
    "To confirm licensing, check with the state insurance department — business "
    "cards and websites are not proof that an agent is licensed, and it is "
    "illegal for unlicensed insurance companies or agents to sell insurance. "
    "Buying from an unlicensed agent or company risks that it will not pay "
    "claims or will not refund premiums on cancellation. For financial strength, "
    "use ratings from independent ratings agencies such as Standard and Poor's, "
    "A.M. Best and Moody's.",
    ["c0217"], PA, "workflow"))

# ---------------------------------------------------------------- c0218
add(make(
    "What information does a carrier need to quote a personal auto policy?",
    "The insurer needs quite a bit of information to price the policy, usually "
    "including the applicant's Social Security number and the vehicle's VIN "
    "(vehicle identification number). It may also use all of the standard rating "
    "factors, and possibly more, to price the policy. Before gathering quotes, "
    "the client should first decide what coverages and policy limits they need, "
    "which is something an agent can help with.",
    ["c0217", "c0218"], PA, "form"))

add(make(
    "How do I make sure I'm comparing auto quotes fairly across companies?",
    "Ask each agent or company for the same coverages and limits and give each "
    "of them the same information. Get the rate quotes and coverage information "
    "in writing, ask about discounts, and find out how much the premium changes "
    "with different deductibles. Be aware the final premium can differ from the "
    "initial quote — for example, if the applicant said they had a perfect "
    "driving record and they do not, the premium will come in higher than the "
    "quote.",
    ["c0218"], PA, "workflow"))

add(make(
    "The client only wants the state minimum liability limits. What should I tell them?",
    "State law sets the minimum amounts of liability coverage required, and "
    "those minimums are too low to fully cover the client if they cause a "
    "serious accident. Most insurers will let them buy higher amounts, or "
    "limits, of liability coverage, often without much increase in premium, so "
    "it is worth quoting the higher limits to show the actual cost difference.",
    ["c0218"], PA, "scenario"))

# ---------------------------------------------------------------- c0219
add(make(
    "What coverage questions should a buyer put to the agent before binding auto coverage?",
    "Worth asking: what limits are available, what coverage state law requires "
    "and what a lender will require if there is a car loan, whether to buy "
    "comprehensive and collision at all given what the car is worth and which "
    "deductibles are available, what the deductible is for uninsured and "
    "underinsured motorist coverage, and what the policy does not cover. Also "
    "ask how credit history and driving record will affect the premium, how an "
    "at-fault and a not-at-fault accident would each affect the policy, and "
    "whether the client can use their own repair shop.",
    ["c0218", "c0219"], PA, "workflow"))

add(make(
    "Is a driver covered if someone outside the household borrows the car, or if a child is away at school?",
    "Those are exactly the questions to put to the agent before binding: whether "
    "the policy covers someone who does not live in the home driving the car, "
    "whether the insured is covered driving someone else's car, whether a child "
    "away at school is covered, and whether the policy covers a rental car. The "
    "consumer guide lists these as open questions for the agent rather than "
    "stating one universal answer, so confirm the terms on the specific policy.",
    ["c0219"], PA, "scenario"))

add(make(
    "How long after buying auto insurance should the actual policy arrive?",
    "An automobile insurance policy is a legal contract explaining the rights "
    "and responsibilities of both the policyholder and the insurance company, "
    "and the buyer receives an actual policy, not a photocopy. If the policy has "
    "not arrived within 30 days, contact the insurance company. The policy "
    "should be kept in home files, the insured should know the name of their "
    "insurer, and questions about it go to the agent or company.",
    ["c0219"], PA, "numeric"))

add(make(
    "How is an auto premium normally billed?",
    "The full premium is due when the policy starts, which is usually every six "
    "months. Many insurance companies will let the insured pay monthly instead, "
    "but doing so will likely mean an extra fee. Paying on time matters, because "
    "some insurers do not accept late payments and an insurer that does accept a "
    "late payment may increase the premium at renewal.",
    ["c0219", "c0220"], PA, "numeric"))

# ---------------------------------------------------------------- c0220
add(make(
    "What auto insurance paperwork should a client keep, and where?",
    "The proof-of-insurance card should be kept in the car at all times, because "
    "most states require it. Everything else goes in a file: the policy, changes "
    "to the policy, renewal notices, correspondence, copies of advertisements, "
    "premium payment receipts, notes of conversations and any claims submitted, "
    "whether completed online or received in the mail and signed. The insured is "
    "also responsible for maintaining the auto, including upkeep and repair, to "
    "keep it in good condition.",
    ["c0220"], PA, "form"))

add(make(
    "What should a driver collect at the scene of an accident?",
    "Exchange names, addresses and insurance company name and phone number with "
    "the other driver; that information is on the proof-of-insurance card in "
    "their car. If you cannot get it, write down their driver's license number "
    "and license plate number. Also get the other car's make, model, year and "
    "plate number, witnesses' names and contact information, the responding "
    "officer's name, badge number and contact information along with when and "
    "where to get the accident report and its number, and the time, date and "
    "exact location with notes on skid marks, weather and road conditions plus a "
    "photo or sketch of the scene.",
    ["c0220"], PA, "workflow"))

add(make(
    "My car was hit by a driver who took off. What do I do first?",
    "Call the police promptly if your car is damaged by a hit-and-run driver or "
    "is stolen. At the scene, call 911 if anyone is injured, and if your car is "
    "drivable move it out of traffic. Because you cannot exchange information "
    "with the other driver, the license plate number and any witness details "
    "become the information your insurance company will need.",
    ["c0220"], PA, "scenario"))

# ---------------------------------------------------------------- c0221
add(make(
    "The repair estimate is only a little more than my deductible. Should I file a claim?",
    "You may want to pay for the repairs without filing a claim. How often you "
    "file claims and the types of claims you file often affect your premium and "
    "whether the insurer will renew your policy, so a claim that only slightly "
    "exceeds the deductible can cost more than it returns. Read the policy "
    "first, since it is the guide to which losses will and will not be covered.",
    ["c0221"], PA, "scenario"))

add(make(
    "What is the process for filing an auto claim?",
    "Call the phone number on your proof-of-insurance card as soon as possible "
    "and ask about the forms or documents needed to support the claim. Each "
    "state has its own laws about the claims process and both the insured and "
    "the insurer must follow them. The insurance company will assign a claims "
    "adjuster, who may be an employee or an independent contractor, to assess "
    "the damages and determine payment; cooperate with the investigation, expect "
    "the adjuster to want to meet and inspect the damage, and keep notes and "
    "dates of conversations with the agent or adjuster.",
    ["c0221"], PA, "workflow"))

add(make(
    "The adjuster's settlement offer seems too low. What are my options?",
    "First try to resolve the differences directly with the insurer; the agent "
    "may be helpful, and it can also help to have your auto repairer meet with "
    "you and the adjuster. Do not feel rushed or pushed into agreeing to "
    "something you are not comfortable with, because the insurer does not have "
    "the last word — ask questions and ask the adjuster for a written "
    "explanation of his decisions. If you still disagree about claim handling or "
    "settlement, ask for help from the consumer services personnel at your state "
    "insurance department.",
    ["c0221", "c0222"], PA, "workflow"))

# ---------------------------------------------------------------- c0222
add(make(
    "What is an appraisal clause and when would I use it?",
    "If you and the insurer disagree specifically about the value of the claim, "
    "rather than about how the claim was handled, you should check your policy "
    "for an appraisal clause. Another option is to hire an attorney or a public "
    "adjuster. A public adjuster is neither an attorney nor a government "
    "employee; states that allow public adjusters require them to be licensed "
    "and to follow certain guidelines, and the state insurance department can "
    "answer questions about them.",
    ["c0222"], PA, "definition"))

add(make(
    "What is the difference between my carrier cancelling my auto policy and non-renewing it?",
    "Cancellation means either you or the insurance company stops the coverage "
    "before the policy's normal expiration date, and the company must give "
    "advance notice if it cancels, with the number of days varying by state. "
    "Non-renewal means the company refuses to renew the policy after it expires "
    "on the expiration date shown on the policy, and the company must give "
    "notice before expiration, again with the number of days varying by state. "
    "Insurance companies generally have the right to not renew a policy, and the "
    "policyholder may also choose not to renew.",
    ["c0222", "c0223"], PA, "compare"))

add(make(
    "Can my insurer cancel my brand-new auto policy for any reason?",
    "In most states, while you are a new policyholder the insurance company can "
    "cancel your policy for any reason, but only for a limited time. After that "
    "window closes there is a limited number of reasons a company can cancel "
    "you, typically only if you do not pay your premium or if you were dishonest "
    "on your application. You, by contrast, can always cancel your policy for "
    "any reason, and if either side cancels the company may refund part of the "
    "premium.",
    ["c0222"], PA, "scenario"))

# ---------------------------------------------------------------- c0223
add(make(
    "My client has been non-renewed and can't find anyone to write them. What now?",
    "Ask the insurer for the reason for the non-renewal, which state regulation "
    "may limit, and if the client does not agree with the explanation for a "
    "cancellation or non-renewal, contact the state insurance department for "
    "advice. If they have shopped around and still cannot find insurance, the "
    "state insurance department is again the place to go — ask whether the state "
    "has an insurance program for high-risk drivers.",
    ["c0223"], PA, "workflow"))

add(make(
    "Before applying for auto insurance, what reports should a consumer check for errors?",
    "Both the credit report and the CLUE report, and both are available free "
    "annually. The free annual credit report comes from annualcreditreport.com "
    "and the free annual CLUE report from choicetrust.com. Checking and "
    "correcting errors in either one before applying matters because insurers use "
    "credit information to build a credit-based insurance score and use the claim "
    "databases to see past claims.",
    ["c0223"], PA, "form"))

# ---------------------------------------------------------------- c0224
add(make(
    "What is commercial property insurance and what does it protect?",
    "Commercial property insurance is a safety net for businesses: just as an "
    "individual protects their home and belongings, a business needs protection "
    "for its buildings, equipment, inventory and even the potential loss of "
    "income. The losses it responds to can come from natural disasters such as "
    "floods, earthquakes or hurricanes, or from other unforeseen events like "
    "fire, theft or vandalism. By covering the cost of repair or replacement it "
    "lets the business resume normal operations as soon as possible.",
    ["c0224"], CP, "definition"))

add(make(
    "What are the main sections of a commercial property policy?",
    "A property policy has the same basic structure as most other commercial "
    "policies and is broken into four main sections. The declarations is the "
    "front section recapping agent information, carrier information, "
    "policyholder information, policy term, limits, deductibles and premiums. "
    "The schedule of forms, directly after the declarations, lists every policy "
    "form and endorsement applicable to the policy. The insuring agreement is "
    "the main coverage form, with the fine print on what the policy covers, "
    "definitions of policy terms, exclusions, and the conditions both carrier "
    "and policyholder must follow for things like claims, notice of cancellation "
    "and non-renewal.",
    ["c0224"], CP, "form"))

add(make(
    "Where in a commercial property policy do I look to find the special endorsements and exclusions that apply?",
    "Go to the schedule of forms, which sits directly after the declarations and "
    "shows a list of all policy forms and endorsements applicable to the policy. "
    "It is the good reference point for identifying special endorsements or "
    "policy exclusions. The exclusions themselves are then spelled out in the "
    "insuring agreement, which is the main coverage form section containing the "
    "fine print, definitions and conditions.",
    ["c0224"], CP, "workflow"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

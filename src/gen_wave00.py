"""Calibration wave: QA pairs written directly from chunk text.

Each pair names the chunk it was grounded in. Answers restate only what the
source says; where the source gives a worked example with specific figures,
the example is carried over intact because those figures are the thing the
model most needs to get right.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make  # noqa: E402

R = []
add = R.append

# ---------------------------------------------------------------- c0018 Auto
add(make(
    "On a commercial auto declarations page, what does it tell me if Liability, "
    "Uninsured Motorist and Underinsured Motorist all show Symbols 7, 8 and 9?",
    "It means those coverages apply to three categories of vehicle: autos "
    "specifically scheduled on the policy (Symbol 7), hired autos (Symbol 8), "
    "and non-owned autos (Symbol 9). So liability and UM/UIM extend not only to "
    "the listed vehicles but also to vehicles the business rents or borrows and "
    "to vehicles it does not own that are used for business.",
    ["c0018"], "Commercial Auto", "form"))

add(make(
    "If Medical Payments shows only Symbol 7 but Comprehensive and Collision show "
    "Symbols 7 and 8, what is actually covered?",
    "Medical Payments applies only to the vehicles scheduled on the policy, "
    "because Symbol 7 means specifically described autos. Comprehensive and "
    "Collision apply both to the scheduled vehicles (Symbol 7) and to hired "
    "vehicles (Symbol 8). A hired vehicle would therefore have physical damage "
    "coverage but no Medical Payments under this declarations page.",
    ["c0018"], "Commercial Auto", "scenario"))

add(make(
    "Which endorsements are most commonly used on a commercial auto policy?",
    "The most commonly used commercial auto endorsements are Additional Insured, "
    "Loss Payee, Waiver of Subrogation, Primary/Non-Contributory, Drive Other Car, "
    "and Named Driver Exclusion.",
    ["c0018"], "Commercial Auto", "endorsement"))

add(make(
    "What is the difference between a blanket and a scheduled Additional Insured "
    "endorsement on commercial auto?",
    "Blanket Additional Insured status applies automatically to any entity the "
    "insured is required to cover by written contract; it can be a separate "
    "endorsement or wording built into a carrier expansion endorsement. A "
    "scheduled endorsement extends Additional Insured status only to the specific "
    "entity listed on the policy. Additional Insured endorsements extend coverage "
    "to parties not named as insureds, such as clients, subcontractors, landlords, "
    "lenders, or business partners.",
    ["c0018"], "Commercial Auto", "compare"))

add(make(
    "What does the coverage symbol for mobile equipment subject to compulsory or "
    "financial responsibility laws do?",
    "It provides coverage for mobile equipment that is subject to compulsory or "
    "financial responsibility laws in the state where the equipment is operated.",
    ["c0018"], "Commercial Auto", "definition"))

# ------------------------------------------------------------------ c0317 WC
add(make(
    "What documents do I need in order to check a workers compensation final "
    "audit for accuracy?",
    "You need four things: a copy of the final audit from the carrier, the audit "
    "information that was originally sent to the carrier, the expired workers "
    "compensation policy, and the Workers Compensation Audit Summary if one "
    "applies.",
    ["c0317"], "Workers Compensation", "workflow"))

add(make(
    "When reviewing a workers compensation final audit returned by the carrier, "
    "what should I be checking?",
    "Focus on three items: the class codes used, the audited payrolls, and the "
    "additional or return premium shown as due. If an Estimated Audit Comparison "
    "was completed beforehand, enter the carrier's final audited payrolls into "
    "that sheet so the calculated final audit premium populates, then confirm "
    "those calculations match the carrier's audit.",
    ["c0317"], "Workers Compensation", "workflow"))

add(make(
    "Which rating factor is expected to change between my estimated audit "
    "spreadsheet and the carrier's final workers compensation audit?",
    "The rating factors should otherwise match what was originally entered, with "
    "the possible exception of the Premium Discount factor. The carrier generates "
    "that factor at audit based on the actual audited payrolls and claims during "
    "the policy year, so it can legitimately differ. Any adjustments you need to "
    "make are entered in the right-hand column of the Estimated Audit spreadsheet "
    "so it matches the carrier audit.",
    ["c0317"], "Workers Compensation", "workflow"))

# ------------------------------------------------------------ c0229 Property
add(make(
    "What does an 80% co-insurance clause next to Building coverage require?",
    "It requires the client to carry a building limit equal to at least 80% of the "
    "building's replacement cost value at the time of loss. For a building valued "
    "at $1,000,000 in full replacement cost, 80% is $800,000, so the insured must "
    "carry at least an $800,000 building limit to be properly insured.",
    ["c0229"], "Commercial Property", "numeric"))

add(make(
    "What happens if the insured carries a limit below the co-insurance "
    "requirement on a commercial property policy?",
    "They become subject to a penalty amount, which the carrier calculates and "
    "deducts at the time of loss. The exact formula is set out in the "
    "co-insurance penalty clause section of the policy form.",
    ["c0229"], "Commercial Property", "numeric"))

add(make(
    "A property declarations page shows Building coverage on Special Form, Limit "
    "of Insurance $532,923, Agreed Value valuation, 80% co-insurance, $1,000 "
    "deductible. What does that mean in practice?",
    "The building limit insured must be within 80% of the building's full "
    "replacement cost value. After the insured pays the $1,000 deductible, the "
    "carrier will pay up to $532,923 to fully replace or repair the building with "
    "the same or like materials. Special Form means the cause of loss is written "
    "on an open-perils basis, and Agreed Value is the valuation method the carrier "
    "and insured settled on.",
    ["c0229"], "Commercial Property", "scenario"))

add(make(
    "Personal property on a commercial property policy shows a $217,000 limit, "
    "$500 deductible, Replacement Cost valuation and 80% co-insurance. How does a "
    "claim settle?",
    "The $217,000 limit must represent at least 80% of the actual value of all "
    "personal property owned in the building, or the insured faces the "
    "co-insurance penalty clause. Assuming the value is correct, on a loss the "
    "insured pays the $500 deductible and the carrier pays the balance to replace "
    "the personal property with the same or similar materials.",
    ["c0229"], "Commercial Property", "scenario"))

# --------------------------------------------------------------- c0048 Crime
add(make(
    "How is the required ERISA bond limit calculated?",
    "The normal required bond limit is 10% of the total assets held inside the "
    "retirement fund. For example, a company with an employee retirement fund "
    "holding $4,000,000 in assets would need an ERISA bond of at least $400,000.",
    ["c0048"], "Crime", "numeric"))

add(make(
    "What is a 3rd Party Crime Bond and who does it protect against?",
    "A 3rd Party Crime Bond, also known as a Fidelity bond, protects against "
    "losses from dishonest acts by a company's own employees as well as theft or "
    "fraud by outside parties who have access to the insured's premises or assets. "
    "Typical exposures are external vendors or contractors with premises or data "
    "access, and outsourced IT service providers.",
    ["c0048"], "Crime", "definition"))

add(make(
    "Give an example of a business that should buy a 3rd Party Crime Bond.",
    "A janitorial service that cleans office buildings at night is a common "
    "example, because its staff have access to sensitive information during "
    "off-hours. The same applies to a residential cleaning contractor that wants "
    "coverage for its employees in the event they are accused of stealing money or "
    "property from a home. Companies that outsource IT services use it to extend "
    "coverage to criminal acts or data breaches caused by the external provider.",
    ["c0048"], "Crime", "scenario"))

add(make(
    "Should crime coverage be written stand-alone or added to a package policy?",
    "Both are available. Stand-alone crime policies often provide more "
    "comprehensive coverage because they are tailored to the specific needs of the "
    "business, and they may offer higher limits and cover a broader range of "
    "claims than crime coverage included on a package or BOP policy.",
    ["c0048"], "Crime", "compare"))

# ------------------------------------------------------------------ c0131 GL
add(make(
    "In a liability policy, what is the difference between a claim and an incident?",
    "A claim is a demand for monetary damages in the form of a lawsuit or legal "
    "notice. An incident is an event that occurs which could potentially give rise "
    "to a claim at a later date. The distinction matters because it is what "
    "separates the two claims-made variations: Claims-Made Reported and "
    "Claims-Made Incident Sensitive.",
    ["c0131"], "General Liability", "definition"))

add(make(
    "What triggers coverage under a Claims-Made Reported (CMR) policy form?",
    "The trigger is the reporting of the claim. A CMR policy requires that both "
    "the incident causing the claim and the claim itself occur within the policy "
    "period, and that the claim be reported to the insurer during the policy "
    "period or during the extended reporting period. You can identify a CMR form "
    "by reviewing the first page of the Insuring Agreement.",
    ["c0131"], "General Liability", "definition"))

add(make(
    "A customer slips on a wet floor in July 2022 on a policy running January 1, "
    "2022 to January 1, 2023, and the lawsuit is served in October 2022. Does a "
    "Claims-Made Reported policy respond?",
    "Yes. The incident occurred during the policy period, the claim was made "
    "during the policy period, and the business promptly reported it to the "
    "carrier in October 2022 as the claims-made reported form requires. All three "
    "conditions are satisfied, so the carrier provides coverage.",
    ["c0131"], "General Liability", "scenario"))

add(make(
    "How does a Claims-Made Incident Sensitive (CMIS) form differ from a "
    "Claims-Made Reported form?",
    "CMIS requires only that the incident occur and be reported to the carrier "
    "during the policy period, even if the claim itself is not reported until "
    "after the policy expires. CMR additionally requires the claim to be made and "
    "reported within the policy period or extended reporting period. The "
    "distinction matters because an injury can occur during a policy period and "
    "take months to a year to become a lawsuit, which is likely to be submitted "
    "only after policy expiration.",
    ["c0131"], "General Liability", "compare"))


if __name__ == "__main__":
    n = append(R)
    print(f"wave00: wrote {n}/{len(R)} records")

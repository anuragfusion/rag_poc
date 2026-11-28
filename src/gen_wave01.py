"""Wave 01: Commercial Auto, chunks c0000-c0024.

Source deck: "Auto- Training - Part 1 and Part 2", Part 1 Coverage
Fundamentals. Every answer is grounded in the cited chunk only. Chunk c0018
is skipped: wave_00 already covers its coverage-symbol declarations reading,
blanket vs scheduled Additional Insured, and the common-endorsement list.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make  # noqa: E402

WAVE = "01"
LOB = "Commercial Auto"
R = []
add = R.append

# ---------------------------------------------------------------- c0000
add(make(
    "What is commercial auto insurance?",
    "Commercial Auto insurance is a specialized type of coverage designed "
    "explicitly for vehicles used in business operations. If vehicles are used "
    "for business purposes it is needed, whether that is a delivery van, a "
    "fleet of trucks or company cars. It exists because businesses rely on "
    "vehicles to transport goods, carry equipment and provide services to "
    "clients, and those commercial vehicles face risks that personal vehicles "
    "do not.",
    ["c0000"], LOB, "definition"))

add(make(
    "Which kinds of businesses typically need a commercial auto policy?",
    "The training names contractors, delivery services and fleet owners as "
    "typical examples, though the list is not limited to these. Contractors "
    "covers construction, plumbing, electrical and other trades that use trucks "
    "and vans for their work. Delivery services are businesses delivering "
    "goods, packages or food, and fleet owners are companies running a fleet of "
    "vehicles for logistics, transportation or passenger service.",
    ["c0000"], LOB, "definition"))

# ---------------------------------------------------------------- c0001
add(make(
    "Why are commercial vehicles treated as a bigger risk than personal vehicles?",
    "Three reasons are given. Increased mileage: commercial vehicles often rack "
    "up more miles on the road, which increases the likelihood of accidents. "
    "Business use: the work itself may involve frequent stops, loading and "
    "unloading of goods, and carrying valuable equipment. Liability exposure: "
    "in an accident the business may be held liable not only for property "
    "damage but also for injuries to others.",
    ["c0001"], LOB, "definition"))

add(make(
    "How is commercial auto different from personal auto insurance?",
    "They differ in vehicle ownership, liability limits and usage. Commercial "
    "Auto covers vehicles owned by a business entity, while personal auto covers "
    "vehicles owned by individuals and their families. Commercial Auto typically "
    "requires higher liability limits because of the increased potential for "
    "severe accidents involving multiple parties, and commercial policies take "
    "into account the specific business use of the vehicles, whether that is "
    "delivery, transportation or providing services.",
    ["c0001"], LOB, "compare"))

add(make(
    "Is commercial auto insurance legally required?",
    "Legal requirements vary by location and by the specific type of business "
    "operation, but almost every state and jurisdiction requires a minimum level "
    "of liability coverage to be carried on vehicles at all times. The minimum "
    "limits vary by state and are typically higher for commercial vehicles than "
    "for personal vehicles because of the potential for larger claims. Some "
    "businesses are also subject to federal or state regulations requiring "
    "particular coverages or higher limits based on their industry.",
    ["c0001", "c0002"], LOB, "definition"))

# ---------------------------------------------------------------- c0002
add(make(
    "What are the parts of a commercial auto policy?",
    "Commercial Auto policies have a similar structure to other policies: the "
    "Declarations, the Schedule List of Forms, the Insuring Agreement (which "
    "contains the Conditions, Definitions and Exclusions), and the Endorsements. "
    "Within that structure the typical coverage components are Liability "
    "Coverage, Physical Damage Coverage, Uninsured/Underinsured Motorist "
    "Coverage, Medical Payments, and Additional Coverages and Endorsements.",
    ["c0002"], LOB, "form"))

add(make(
    "What does auto liability coverage actually pay for?",
    "Liability Coverage is the foundation of the commercial auto policy and "
    "protects against bodily injury and property damage the business might be "
    "held legally responsible for in an accident involving its vehicles. It "
    "extends to third parties affected by the accident, such as other drivers, "
    "passengers, pedestrians or property owners. It is not intended to cover "
    "damage to the company vehicle or injuries to the company's own driver.",
    ["c0002"], LOB, "definition"))

# ---------------------------------------------------------------- c0003
add(make(
    "Our delivery van hit another car and both vehicles and both drivers were "
    "banged up. What does liability pay and what does it not?",
    "Liability coverage helps cover the medical expenses of the other driver and "
    "the damage to the other party's vehicle. It will not cover the damage to "
    "your own van or the injuries to your own driver. For those you need other "
    "parts of the policy, specifically Physical Damage Coverage for the vehicle "
    "and Medical Payments Coverage for the driver, assuming they are included on "
    "the policy.",
    ["c0002", "c0003"], LOB, "scenario"))

add(make(
    "What is the difference between a per person limit and a per accident limit?",
    "The Per Person Limit is the maximum the insurance company will pay for "
    "bodily injury to a single individual in an accident involving your "
    "commercial vehicle. The Per Accident Limit is the maximum it will pay for "
    "all bodily injuries and property damage in a single accident. The two can "
    "either be split with different amounts, or combined into a single limit "
    "that applies to everything.",
    ["c0003"], LOB, "compare"))

add(make(
    "What does a limit shown as $100,000/$300,000 mean on an auto policy?",
    "That is split-limit notation: $100,000 per person and $300,000 per accident. "
    "The policy will pay up to $100,000 for bodily injury to a third party, and "
    "up to $300,000 for damage to the other vehicle, property or other costs "
    "associated with the accident. If medical bills for an injured party exceed "
    "$100,000, the insured is responsible for anything over that amount.",
    ["c0003"], LOB, "numeric"))

add(make(
    "What range do commercial auto liability limits generally fall in?",
    "In general, auto liability limits can range anywhere from $50,000 to "
    "$1,000,000. Those limits break down into two primary types, a per person "
    "limit for bodily injury to a single individual and a per accident limit for "
    "all bodily injuries and property damage in one accident, and they may be "
    "written either split or combined into a single limit.",
    ["c0003"], LOB, "numeric"))

# ---------------------------------------------------------------- c0004
add(make(
    "Split limits or combined single limit, which should I be recommending?",
    "Combined Single Limit is the more simplified approach and the most "
    "recommended limit structure, because it removes the potential for having "
    "inadequate limits between the per person and per accident amounts. With a "
    "CSL there is a single overall limit applying to both bodily injury and "
    "property damage, so a $300,000 CSL can be used for bodily injury, property "
    "damage or a combination of both as needed. With split limits the per person "
    "and per accident amounts are stated separately and the insured is exposed "
    "once either one is used up.",
    ["c0003", "c0004"], LOB, "compare"))

add(make(
    "Is it enough to just write the state minimum liability limit for a business?",
    "Meeting the state minimum is essential for legal compliance, but minimum "
    "requirements may not offer sufficient protection for a business. In a "
    "serious accident involving multiple parties medical expenses escalate "
    "quickly, and property damage claims can be costly if a business vehicle "
    "damages valuable property such as other vehicles, buildings or "
    "infrastructure. Most insureds focus only on premium cost, but the real "
    "concern should be the cost of not having adequate protection.",
    ["c0004"], LOB, "scenario"))

add(make(
    "How do I figure out what liability limit to recommend to a client?",
    "The rule of thumb is to determine the value of the business's assets, or "
    "its revenue, and then recommend a liability limit equal to or greater than "
    "that amount so the client is properly protected in the event of a lawsuit. "
    "The more assets a business has, the more of a target it becomes for "
    "litigation. If the business has high-valued assets that would exceed a "
    "$1,000,000 limit, an Umbrella policy should be recommended for additional "
    "coverage on top.",
    ["c0004", "c0005"], LOB, "workflow"))

# ---------------------------------------------------------------- c0005
add(make(
    "What is the difference between collision and comprehensive coverage?",
    "They are the two parts of Physical Damage coverage, which pays for repair "
    "or replacement of the insured vehicles regardless of fault. Collision pays "
    "for repair or replacement of the insured's vehicle after a collision with "
    "another vehicle or object, for example when an ABC company truck hits a "
    "concrete barrier. Comprehensive pays for non-collision incidents such as "
    "theft, vandalism, hail damage or hitting an animal, for example when ABC "
    "company's truck is stolen from the company parking lot.",
    ["c0005"], LOB, "compare"))

add(make(
    "What are the valuation options for physical damage on a commercial auto policy?",
    "Physical Damage limits work differently from liability limits: the amount "
    "paid out is determined by the valuation form the vehicles are written on, "
    "which can be Actual Cash Value (ACV), Replacement Cost (RC) or Stated "
    "Amount. Replacement Cost means the carrier replaces the vehicle with a new "
    "one of similar make and model without discounting for age, mileage or "
    "condition at the time of loss. It is the most preferred valuation but is "
    "not commonly offered by carriers for commercial auto policies.",
    ["c0005"], LOB, "definition"))

# ---------------------------------------------------------------- c0006
add(make(
    "What does actual cash value mean when a company truck is totaled?",
    "Actual Cash Value means the carrier pays up to the current value of the "
    "vehicle at the time of loss, taking the vehicle's depreciation into "
    "account. If a 2018 Jeep were totaled in 2023, the carrier would not pay the "
    "cost of a new 2023 Jeep but the present-day value of the 2018 based on its "
    "age, mileage and condition. ACV is the most common valuation form used by "
    "carriers, but it often leads to disagreement between carrier and insured "
    "over what the vehicle was worth and in most cases leaves a financial gap "
    "for the insured on a total loss.",
    ["c0006"], LOB, "definition"))

# ---------------------------------------------------------------- c0007
add(make(
    "How does Stated Amount valuation work?",
    "Stated Amount lets the insured and the insurance company agree on the value "
    "of the vehicle ahead of time, which is then shown on the policy as a "
    "specific limit of physical damage coverage for that vehicle. On a covered "
    "claim such as a total loss from an accident or theft, the carrier pays out "
    "the agreed-upon Stated Amount limit regardless of the vehicle's actual "
    "market value or depreciation at the time of loss. It is presented as a "
    "compromise between Replacement Cost and Actual Cash Value, and is "
    "especially useful for classic cars, rare vehicles or those with sentimental "
    "value.",
    ["c0006", "c0007"], LOB, "definition"))

add(make(
    "What is the difference between uninsured and underinsured motorist coverage?",
    "Uninsured Motorist Coverage protects the business when its vehicle is in an "
    "accident with a driver who has no insurance at all, so the at-fault driver "
    "cannot compensate for the injuries or property damage; the insured's own "
    "policy steps in to take care of the damages. Underinsured Motorist Coverage "
    "applies when the at-fault driver does have insurance but the limits are "
    "insufficient to cover the full cost of the damages, and it makes up the "
    "difference for the insured.",
    ["c0007"], LOB, "compare"))

# ---------------------------------------------------------------- c0008
add(make(
    "What limit is uninsured/underinsured motorist coverage usually written at?",
    "In a typical scenario the UM/UIM limits are set to match the liability "
    "limits of the insured's commercial auto policy, giving equivalent "
    "protection against uninsured or underinsured drivers. If the liability "
    "limit on the policy shows $1,000,000, the UM/UIM coverage will likely "
    "default to the same. Some carriers do allow these limits to be lowered "
    "manually, but the insured has to sign a waiver acknowledging they want "
    "limits lower than the liability limit shown on the policy.",
    ["c0007", "c0008"], LOB, "numeric"))

add(make(
    "What is MedPay on a commercial auto policy?",
    "Medical Payments coverage, known as MedPay, is a separate limit on the "
    "policy that pays medical expenses for injuries to the driver or passengers "
    "inside the insured's commercial vehicle, regardless of who is at fault. For "
    "example, if ABC company's shuttle van is in an accident and the driver and "
    "passengers are injured, Medical Payments helps cover their medical bills. "
    "Limits are generally smaller, somewhere between $5,000 and $15,000, and the "
    "limit applies separately to each person in an accident although the policy "
    "will not pay above the limit shown.",
    ["c0008"], LOB, "definition"))

add(make(
    "Our driver's medical bills blew past the MedPay limit. What else can he use?",
    "The policy will not pay above the Medical Payments limit shown, so the "
    "employee has the option of finding additional coverage under his personal "
    "health insurance. If he was injured while on company time, he may also be "
    "able to file for additional coverage under Workers Compensation. MedPay "
    "limits are generally small, between $5,000 and $15,000, and apply "
    "separately per person.",
    ["c0008"], LOB, "scenario"))

# ---------------------------------------------------------------- c0009
add(make(
    "A client's passenger was hurt riding in a company van and her bills exceed "
    "our medical payments limit. What happens next?",
    "A third-party passenger whose medical costs exceed the policy limit has the "
    "option of finding additional coverage under her own personal health "
    "insurance, or she can file a lawsuit against the company. If she sues, that "
    "would trigger the primary Liability Limit on the policy for coverage.",
    ["c0009"], LOB, "scenario"))

add(make(
    "What is Personal Injury Protection and when does it apply instead of MedPay?",
    "Personal Injury Protection (PIP) provides financial protection for medical "
    "expenses, lost wages and other related costs from injuries sustained in a "
    "car accident, regardless of who is at fault. It essentially replaces "
    "Medical Payments coverage in no-fault states, where each driver's insurance "
    "pays for their own injuries and damages no matter who caused the accident. "
    "The specific benefits and limits vary significantly from state to state "
    "because PIP is state-specific and subject to each jurisdiction's laws.",
    ["c0009"], LOB, "compare"))

add(make(
    "Which states are listed as no-fault states where PIP is commonly available?",
    "The states listed are Florida, New York, Michigan, Pennsylvania, New "
    "Jersey, Massachusetts, Hawaii, Kentucky, Kansas and Minnesota. These are "
    "given as some of the no-fault states where PIP is commonly available, in "
    "which each driver's insurance pays for their own injuries and damages "
    "regardless of who caused the accident.",
    ["c0009"], LOB, "definition"))

add(make(
    "Does the deductible apply to the liability portion of a commercial auto policy?",
    "No. While most commercial insurance policies show deductibles, they apply "
    "only to physical damage coverage for the insured's own vehicle. Deductibles "
    "do not apply to any of the Liability coverages.",
    ["c0009", "c0010"], LOB, "numeric"))

# ---------------------------------------------------------------- c0010
add(make(
    "What deductible amounts are typical on commercial auto physical damage?",
    "Typical deductible amounts range anywhere from $500 to $2,500 for the "
    "Comprehensive and Collision coverages under the physical damage portion of "
    "the policy. The deductible can be the same or different between "
    "Comprehensive and Collision, and it can vary from one vehicle to another. "
    "For example a higher valued vehicle such as a Mercedes Benz may carry a "
    "higher required deductible than a Toyota Camry, depending on the carrier's "
    "underwriting guidelines.",
    ["c0010"], LOB, "numeric"))

add(make(
    "What is the difference between liability only and full coverage on a vehicle?",
    "Liability Only covers third-party bodily injury and property damage caused "
    "by the insured vehicle when the business or employee is at fault, but does "
    "not pay to repair or replace the business's own vehicle; businesses often "
    "choose it to meet legal requirements on an older or low-value vehicle. Full "
    "Coverage adds repair or replacement of the insured's vehicle on top of the "
    "third-party bodily injury and property damage. Full coverage is not legally "
    "required unless the vehicle has an outstanding loan or lease balance owed "
    "to a bank or lender.",
    ["c0010"], LOB, "compare"))

add(make(
    "Can some vehicles on one policy have full coverage and others liability only?",
    "Yes. It is possible for a business with multiple vehicles on a policy to "
    "carry full coverage on some and liability only on others. You tell them "
    "apart on the declarations: if a vehicle has full coverage you will see a "
    "deductible amount shown under Collision and Comprehensive, and if a vehicle "
    "is liability only the deductible under Collision and Comprehensive will be "
    "missing.",
    ["c0010"], LOB, "form"))

# ---------------------------------------------------------------- c0011
add(make(
    "The declarations show 4 vehicles with a $500 deductible under both "
    "Comprehensive and Collision next to each one. What does that tell me?",
    "It tells you full coverage applies to all 4 vehicles. A deductible shown "
    "under both Comprehensive and Collision is the marker for full coverage, so "
    "with a $500 deductible listed against each of the four vehicles, every one "
    "of them carries physical damage coverage in addition to liability.",
    ["c0011"], LOB, "form"))

add(make(
    "On a dec page with 5 vehicles, the Collision deductible is blank except for "
    "vehicles 2 and 5. Which ones are liability only?",
    "Vehicles 1, 3 and 4 are liability only. A missing deductible under Collision "
    "and Comprehensive is the sign that only liability exists for that vehicle, "
    "so the three with no deductible shown carry liability only, while vehicles "
    "2 and 5 have a deductible and therefore physical damage coverage.",
    ["c0011"], LOB, "form"))

# ---------------------------------------------------------------- c0012
add(make(
    "What additional coverages should I be reviewing on a commercial auto account?",
    "The additional coverages to review are Hired and Non-Owned Auto, Rental "
    "Reimbursement, Towing and Labor, Loan/Lease Gap, and Motor Truck Cargo. "
    "Hired and Non-Owned provides liability protection when vehicles the insured "
    "does not own, such as rental cars or employee-owned vehicles, are used for "
    "business and injure a third party. Rental Reimbursement pays for a rental "
    "vehicle while the insured vehicle is being repaired or replaced after a "
    "covered loss, Towing and Labor pays towing and labor costs after a "
    "breakdown, Loan/Lease Gap pays the gap between the actual cash value paid "
    "and the outstanding loan or lease balance on a total loss, and Motor Truck "
    "Cargo protects goods being transported in the insured vehicle.",
    ["c0012"], LOB, "definition"))

add(make(
    "My employee ran a work errand in his own car and caused an accident. Are we covered?",
    "Only if Non-Owned Auto Liability has been added. Standard commercial auto "
    "typically covers owned vehicles only, so Hired and Non-Owned Liability is "
    "what protects the business against liability from accidents involving "
    "vehicles the business uses but does not own. The non-owned part is "
    "specifically for an employee using their personal vehicle for work-related "
    "tasks such as running errands, visiting clients or attending meetings.",
    ["c0012"], LOB, "scenario"))

add(make(
    "Does Hired and Non-Owned Auto include physical damage automatically?",
    "No. Hired and Non-Owned Auto has both Liability and Physical Damage "
    "coverage parts available, but neither is automatically included and both "
    "must be added separately when quoting. Hired Auto Physical Damage applies "
    "to rented or leased vehicles used for business and protects the business if "
    "the rented vehicle is damaged by accident, theft, vandalism or other "
    "covered perils. Non-Owned Auto Physical Damage covers damage to non-owned "
    "vehicles used for business, such as an employee's personal vehicle damaged "
    "in an accident while conducting business tasks.",
    ["c0012"], LOB, "exclusion"))

# ---------------------------------------------------------------- c0013
add(make(
    "What limit applies to Hired and Non-Owned Auto, and can it go on the GL policy?",
    "Limits for Hired and Non-Owned Auto match the primary Liability limit for "
    "the policy. It is typically an additional coverage added under the "
    "commercial auto policy, but you will sometimes see it added to the General "
    "Liability policy instead. That happens where the business owns no vehicles "
    "to insure under a commercial auto policy but still wants protection because "
    "employees use their own vehicles for business or the business rents "
    "vehicles.",
    ["c0013"], LOB, "numeric"))

add(make(
    "What does a rental reimbursement limit of $30/60 Days mean?",
    "It means the carrier will reimburse the insured up to $30 per day for a "
    "rental vehicle, for a maximum of 60 days. Rental Reimbursement limits are "
    "usually set as a specific dollar amount per day up to a maximum number of "
    "days, and both figures vary and should be discussed with the client. It is "
    "recommended not to go below $30 per day, because nearly all rental cars "
    "cost at least that amount or more.",
    ["c0013"], LOB, "numeric"))

add(make(
    "How does rental reimbursement actually pay out?",
    "It is an optional coverage that provides financial assistance for the cost "
    "of renting a temporary replacement vehicle while an insured vehicle is out "
    "of commission due to a covered loss, so the business can continue daily "
    "activities without major disruption. Because it is a reimbursement "
    "coverage, the insured typically pays the rental costs up front and then "
    "submits them to the insurance carrier afterward for reimbursement.",
    ["c0013"], LOB, "workflow"))

# ---------------------------------------------------------------- c0014
add(make(
    "Does towing and labor coverage require a covered loss to trigger?",
    "No. Towing and Labor applies whether the vehicle breaks down from "
    "mechanical issues or from an accident, and does not have to involve a "
    "covered loss to trigger coverage. It is optional coverage providing "
    "emergency roadside service and towing expenses when an insured vehicle "
    "breaks down or becomes disabled and cannot be driven safely to a repair "
    "facility.",
    ["c0014"], LOB, "definition"))

add(make(
    "How is a towing and labor limit usually shown on the policy?",
    "It is usually shown as a flat limit between $200 and $500 per disablement. "
    "It is an inexpensive coverage and is always recommended to be included on a "
    "commercial auto policy.",
    ["c0014"], LOB, "numeric"))

add(make(
    "What is Loan/Lease Gap coverage for?",
    "Loan/Lease Gap coverage guarantees to pay the gap between the Actual Cash "
    "Value of the vehicle and the balance remaining on the loan or lease in the "
    "event of a total loss. It matters because most carriers pay vehicle losses "
    "on an Actual Cash Value basis, so when a vehicle is totaled in a severe "
    "accident or theft the insurance payout may not be enough to cover the "
    "remaining balance owed to the bank. It is essential for businesses that "
    "finance or lease their vehicles.",
    ["c0014"], LOB, "definition"))

# ---------------------------------------------------------------- c0015
add(make(
    "Is there a limit shown for Loan/Lease Gap coverage, and does it come automatically?",
    "No specific limit applies to Loan/Lease Gap; it simply states it will pay "
    "any amount or difference between the Actual Cash Value of the vehicle and "
    "the outstanding balance owed to the bank. It must be manually added or "
    "requested when quoting coverage, although it is sometimes included on "
    "carrier coverage enhancement endorsements.",
    ["c0015"], LOB, "endorsement"))

add(make(
    "When should I be offering Loan/Lease Gap coverage to a client?",
    "The rule of thumb is that if a business has a loss payee on the policy "
    "because of an outstanding loan or lease on a vehicle, Loan/Lease Gap "
    "coverage should be offered. The loss payee is the signal that there is a "
    "balance owed that an Actual Cash Value settlement may not cover.",
    ["c0015"], LOB, "workflow"))

add(make(
    "What is Motor Truck Cargo coverage and who needs it?",
    "Motor Truck Cargo protects businesses and trucking companies that transport "
    "goods and cargo for others, giving financial protection if the cargo being "
    "transported is damaged, lost or stolen during transit. It should be "
    "purchased by any business transporting goods, merchandise, raw materials or "
    "any other type of cargo. It covers cargo while in the care, custody and "
    "control of the insured, trucking company or transporter, and usually "
    "includes perils such as collision, fire, theft, overturning and other "
    "accidental damage during transit.",
    ["c0015", "c0016"], LOB, "definition"))

# ---------------------------------------------------------------- c0016
add(make(
    "How should a Motor Truck Cargo limit be set and how is cargo valued?",
    "The policy limit can vary based on the insured's needs and should match the "
    "maximum value of cargo being transported at one time. Valuation for cargo "
    "is usually on an Agreed Amount basis, meaning the carrier agrees to pay up "
    "to the Agreed Amount stated on the policy in the event of a loss. That "
    "works similarly to Stated Amount valuation for vehicles.",
    ["c0016"], LOB, "numeric"))

add(make(
    "Why do commercial auto policies use coverage symbols?",
    "Because many different coverages can apply to different vehicles, it would "
    "otherwise be complicated to understand what coverage applies at both the "
    "policy level and the vehicle-specific level. To make coverage easier for "
    "businesses to manage and understand, carriers developed Coverage Symbols: "
    "numerical codes assigned to different types of vehicles and types of "
    "coverage that indicate the specific types of coverage a policy provides.",
    ["c0016"], LOB, "definition"))

add(make(
    "What is the difference between Symbol 1 and Symbol 2 on a commercial auto policy?",
    "Symbol 1 is Any Auto and provides coverage for any auto that is owned, "
    "hired or borrowed by the insured for use in their business; it is the "
    "preferred symbol to use when obtaining insurance. Symbol 2 is Owned Autos "
    "Only and covers only the autos the insured owns and uses for business "
    "purposes. Symbol 2 is described as a more common symbol used for auto "
    "policies, while Symbol 1 is the broader and preferred option.",
    ["c0016"], LOB, "compare"))

# ---------------------------------------------------------------- c0017
add(make(
    "What is the difference between coverage Symbol 3 and Symbol 4?",
    "Symbol 3 is Owned Private Passenger Autos Only, which covers only the "
    "private passenger autos owned by the insured and used for business "
    "purposes. Symbol 4 is Owned Autos Other Than Private Passenger Autos Only, "
    "which covers only the owned autos that are not private passenger vehicles "
    "and are used for business purposes. They are the two halves of an owned "
    "fleet split by vehicle type.",
    ["c0017"], LOB, "compare"))

add(make(
    "Which coverage symbol is the most commonly used on auto policies?",
    "Symbol 7, Specifically Described Autos, is described as the most commonly "
    "used symbol for auto policies. It provides coverage only for the autos that "
    "are specifically listed on the policy, so anything not scheduled is not "
    "picked up by a coverage shown against Symbol 7.",
    ["c0017"], LOB, "numeric"))

add(make(
    "Which symbols cover hired and non-owned autos?",
    "Symbol 8 is Hired Autos Only and provides coverage for autos that are "
    "leased, hired, rented or borrowed by the insured for use in their business. "
    "Symbol 9 is Non-Owned Autos Only and provides coverage for autos that are "
    "not owned, hired or leased by the insured but are used for business "
    "purposes. The two are separate symbols, so both must be shown if the "
    "insured needs hired and non-owned exposure picked up.",
    ["c0017"], LOB, "compare"))

add(make(
    "What do Symbol 5 and Symbol 6 refer to?",
    "Symbol 5 is Owned Autos Subject to No-Fault, which covers only the autos "
    "owned by the insured that are subject to no-fault laws in the state where "
    "they are operated. Symbol 6 is Owned Autos Subject to a Compulsory "
    "Uninsured Motorists Law, which covers only the owned autos subject to "
    "compulsory uninsured motorist laws in the state where they are operated. "
    "Both are state-law driven symbols applying to owned vehicles.",
    ["c0016", "c0017"], LOB, "definition"))

# ---------------------------------------------------------------- c0019
add(make(
    "How do I confirm whether a policy actually carries Additional Insured status?",
    "Review the Schedule of Endorsements page, which is normally located after "
    "the declarations section of the policy. That is the best way to check "
    "whether Additional Insured status is on the policy, whether it is written "
    "on a blanket or a scheduled basis.",
    ["c0019"], LOB, "form"))

add(make(
    "What does a Loss Payee endorsement do on a commercial auto policy?",
    "It protects the interests of lienholders or other entities with a financial "
    "interest in the insured commercial vehicles. When a business finances or "
    "leases its vehicles, the lender or leasing entity becomes the lienholder "
    "and holds a financial stake until the outstanding balance is paid in full, "
    "so any lender or lienholder for a vehicle on the policy must always be "
    "scheduled by issuing the Loss Payee Endorsement. It ensures the lender is "
    "notified and has a vested interest in claims on those vehicles, and on a "
    "covered loss the claim payment is issued jointly to the named insured and "
    "the loss payee.",
    ["c0019"], LOB, "endorsement"))

add(make(
    "A financed truck with a loss payee gets totaled. Who gets paid first?",
    "The lender does. Any amount paid by the carrier is applied toward the "
    "outstanding balance owed to the lender first, before the insured receives "
    "any payment, in order to pay off the loan. If the claim payment does not "
    "cover the loan balance, the insured is responsible for paying the lender "
    "the remaining balance immediately, which is exactly the situation "
    "Lease/Loan Gap coverage is meant to solve.",
    ["c0019"], LOB, "scenario"))

# ---------------------------------------------------------------- c0020
add(make(
    "What is a waiver of subrogation and when is it used?",
    "A waiver of subrogation waives the insurer's right to seek recovery from a "
    "third party that may be responsible for a loss covered by the policy. It is "
    "used in situations such as a contractor hired to perform work for a "
    "building owner or tenant, where the parties want to ensure that if there is "
    "a claim or bodily injury due to the contractor's operations or work "
    "product, the contractor cannot seek recovery from the building owner or "
    "tenant. Like Additional Insured, it can apply on either a blanket basis or "
    "a scheduled endorsement.",
    ["c0020"], LOB, "endorsement"))

add(make(
    "What does a Primary and Non-Contributory endorsement accomplish?",
    "It states that the policy's coverage is primary and that any other "
    "insurance available is non-contributory. It is used where two policies "
    "could apply to the same loss, specifying which carrier pays claims first "
    "without regard to other available insurance, which helps prevent disputes "
    "between insurers over which policy is responsible. It can apply on either a "
    "blanket or a scheduled basis and can be located by reviewing the Schedule "
    "of Forms after the Declarations section of the policy.",
    ["c0020"], LOB, "endorsement"))

# ---------------------------------------------------------------- c0021
add(make(
    "What is the Drive Other Car endorsement?",
    "The Driver of Other Car (DOC) endorsement, also known as Drive Other Car or "
    "Broadened Coverage for Named Individuals, extends coverage to specific "
    "individuals who are not typically listed as drivers on the policy but have "
    "permission from the insured business to drive certain non-owned or hired "
    "vehicles for business purposes. It comes into play when employees or "
    "executives occasionally use vehicles not owned or registered to the "
    "business but still need insurance protection while using them for work.",
    ["c0020", "c0021"], LOB, "endorsement"))

add(make(
    "Our sales rep's company car is in the shop so he borrowed a friend's car to "
    "go see a client. Is he covered?",
    "Not under the standard policy. Because the borrowed personal car is not "
    "owned by the company and is not listed on the business's commercial auto "
    "policy, there would typically be no coverage in case of an accident. If the "
    "company carries the Driver of Other Car endorsement, however, the rep is "
    "covered while driving the borrowed car for business purposes, and the "
    "endorsement would respond to an accident on that business trip, limiting "
    "the exposure for both the company and the friend who owns the car.",
    ["c0021"], LOB, "scenario"))

# ---------------------------------------------------------------- c0022
add(make(
    "What does a Named Exclusion endorsement do?",
    "A Named Exclusion endorsement specifically identifies certain individuals or "
    "entities to be excluded from coverage under the policy. It lets the "
    "insurance company exclude coverage for specific drivers, vehicles or even "
    "certain types of activities, which limits the scope of protection the "
    "policy provides. Common reasons for using it include excluding high-risk "
    "drivers with poor driving records, preventing coverage for vehicles not "
    "owned by the business, or excluding certain types of cargo that are "
    "hazardous or prone to frequent damage.",
    ["c0021", "c0022"], LOB, "exclusion"))

add(make(
    "Can I assume the endorsements I learned are the same on every commercial auto policy?",
    "No. Carrier policy forms, wording and endorsements will vary by state and "
    "by industry. Because of that it is always good practice to review the list "
    "of Scheduled Forms and Endorsements on each individual policy to understand "
    "which endorsements or exclusions actually apply, rather than assuming the "
    "standard set is in place. Excluded drivers in particular are worth close "
    "attention.",
    ["c0022"], LOB, "workflow"))

add(make(
    "What special factors make commercial auto tricky to place and maintain?",
    "Commercial Auto is described as a finicky coverage to place and maintain "
    "properly, with several nuances to take into account: the importance of "
    "Named Insureds, understanding the garaging location versus the business "
    "location, the importance of rating for drivers, understanding vehicle use, "
    "confirming personal vehicle use, understanding specialized vehicles and "
    "attached equipment, and confirming vehicle driving radius.",
    ["c0022"], LOB, "workflow"))

# ---------------------------------------------------------------- c0023
add(make(
    "Does the named insured have to match the vehicle title on a commercial auto policy?",
    "Yes. The Named Insured on a commercial auto policy must match the title of "
    "the vehicle, because the Named Insured represents the entity or business "
    "that legally owns the vehicles and is responsible for their operation. A "
    "mismatch between the Named Insured and the vehicle title could result in "
    "coverage gaps, claim denials, or policy cancellations.",
    ["c0022", "c0023"], LOB, "workflow"))

add(make(
    "The owner has a truck titled in his personal name but uses it for the business. "
    "How do we handle that?",
    "Owner-titled vehicles used for business should still be covered under the "
    "commercial auto policy, but with careful consideration: they may be "
    "classified as Non-Owned or Hired Auto, since they are not owned by the "
    "business but are used in its operations. Depending on the carrier's rules "
    "it may be necessary to use separate policies or endorsements, with a "
    "personal auto policy for personal use and a separate endorsement on the "
    "commercial policy extending coverage to the business use. Either way the "
    "carrier must be told the vehicle is used for business, because open "
    "communication is what prevents coverage gaps and claim denials.",
    ["c0023"], LOB, "scenario"))

# ---------------------------------------------------------------- c0024
add(make(
    "What is the difference between the insured location and the garaging location?",
    "The insured location is the physical business address where operations are "
    "conducted, while the garaging location is the physical address where the "
    "vehicles are parked or stored when they are not in use. These two addresses "
    "may not be the same, so it is essential to verify whether vehicles are "
    "taken home by the owner or employees at night or whether they are left on "
    "the business premises.",
    ["c0024"], LOB, "compare"))

add(make(
    "Why does it matter where a client's vehicles are garaged at night?",
    "It significantly affects premium and coverage. Vehicles garaged at the "
    "business location will likely carry a lower premium because the carrier "
    "considers them lower risk when they are not taken home or to a different "
    "location every night. Rates are also affected by zip code, so a zip code "
    "closer to a city will rate higher than one in a more suburban or rural "
    "area.",
    ["c0024"], LOB, "workflow"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

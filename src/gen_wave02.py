import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make

WAVE = "02"
R = []
add = R.append
CA = "Commercial Auto"
CR = "Crime"

# ---------------- c0025 ----------------
add(make(
    "Why does the zip code matter when we rate a commercial auto policy?",
    "Premiums and rates are affected by zip codes because the carrier is pricing the "
    "traffic exposure of the area the vehicles operate in. Rates for zip codes closer "
    "to a city will be higher than those out in a more suburban or rural area. That is "
    "why garaging location is collected as a rating item rather than just the mailing "
    "address of the business.",
    ["c0025"], CA, "definition"))

add(make(
    "Do we have to list the owner on the commercial auto policy if he only drives the truck occasionally?",
    "Yes. All regular drivers of the insured commercial vehicles must be listed on the "
    "policy, including employees, executives, and even business owners if they drive the "
    "vehicles. Failure to list drivers accurately could result in coverage gaps or even "
    "policy nullification in case of an accident involving an unlisted or excluded driver.",
    ["c0025"], CA, "scenario"))

add(make(
    "What are the general underwriting cutoffs for who may operate a company vehicle?",
    "In general, carrier underwriting guidelines will not allow any person under the age "
    "of 21, or any person with 3 or more moving violations in the last 3 years, to "
    "operate company vehicles. Carriers consider anyone under 21 not to have enough "
    "driving experience in general, and any person with more than 3 moving violations is "
    "treated as too high a risk for claims. Drivers are a primary rating factor, so any "
    "driver with moving violations will push the premium higher.",
    ["c0025"], CA, "numeric"))

# ---------------- c0026 ----------------
add(make(
    "What is an MVR and when do carriers want one on a commercial auto account?",
    "An MVR is a Motor Vehicle Report, the driving record a carrier wants to see on any "
    "person operating the insured vehicles to confirm they are a safe driver. Some "
    "carriers require MVRs to be run prior to binding coverage. A good agent will have a "
    "contract with a third-party platform, such as LexisNexis, to run MVRs any time a new "
    "driver is added to the policy.",
    ["c0026"], CA, "definition"))

add(make(
    "Why is understanding the exact use of a vehicle so important on a commercial auto submission?",
    "Commercial vehicles serve diverse purposes, from transporting goods and employees to "
    "making deliveries or providing specialized services, and the level of risk associated "
    "with each use varies significantly, so premiums and coverage depend on assessing that "
    "use accurately. Failing to disclose the precise use of a commercial vehicle can lead "
    "to inadequate coverage or denied claims.",
    ["c0026"], CA, "workflow"))

add(make(
    "Does a mid-term driver change affect the premium on a commercial auto policy?",
    "It can. Removing or adding drivers mid-term can result in a premium change, depending "
    "on the carrier, because drivers are a primary rating factor of an auto policy. Any "
    "drivers with moving violations will cause the premium to be higher, which is also why "
    "carriers want MVRs run whenever a new driver is added.",
    ["c0025", "c0026"], CA, "scenario"))

# ---------------- c0027 ----------------
add(make(
    "A nursing home wants an auto quote but I was told carriers won't write them. Is there any way to get it done?",
    "There may be. Most carrier appetites refuse to write coverage for nursing homes "
    "because they assume the exposure includes transporting patients for emergency or "
    "non-emergency purposes, which is considered too risky. However, if the executive staff "
    "is provided a company vehicle as a perk, or there is a company car for administrative "
    "staff to run general errands to the bank or pick up medical supplies, it is likely the "
    "underwriter will make the exception and approve you to quote. Carrier appetites are "
    "finicky on commercial auto, so the right scenario can earn an exception.",
    ["c0026", "c0027"], CA, "scenario"))

add(make(
    "How do carriers treat personal use of a business vehicle?",
    "Most carriers exclude coverage for vehicles being driven for personal use, or they "
    "require a special endorsement to be added to the policy for that coverage. That is why "
    "you must confirm whether the vehicles are used strictly for business purposes or are "
    "also driven personally, and always disclose any personal use to the underwriter so "
    "there are no gaps in coverage or risk of denied claims.",
    ["c0027"], CA, "exclusion"))

add(make(
    "The owner's wife and teenage son also drive the company truck at home. What do I need to do?",
    "If the vehicles are driven for personal use, you must confirm whether any other member "
    "of the household, such as a spouse or children, operates the vehicle, and if so they "
    "need to be added as drivers on the policy. It is unlikely the carrier will allow any "
    "children to operate the vehicle if they are under the age of 21. Disclose the personal "
    "use to the underwriter either way, since some carriers exclude personal use entirely "
    "and others need a special endorsement added.",
    ["c0027"], CA, "scenario"))

# ---------------- c0028 ----------------
add(make(
    "How is equipment attached to a commercial vehicle insured?",
    "If a vehicle has equipment attached to it, as is common for contractors or "
    "transportation vehicles, the value of the equipment must be listed separately or added "
    "to the value of the vehicle in order to be covered. Make the underwriter aware of any "
    "vehicles with equipment so they can explain how to ensure proper coverage.",
    ["c0028"], CA, "scenario"))

add(make(
    "What counts as a specialized vehicle that I should flag to the underwriter?",
    "Watch for trucks with specific equipment or modifications, trailers, refrigerated "
    "vehicles, and vehicles used for unique industries like construction or food services. "
    "Each of these may require additional endorsements or coverage tailored to its specific "
    "risks and usage, so they should not be submitted as ordinary scheduled autos.",
    ["c0028"], CA, "definition"))

add(make(
    "What radius of driving ranges do carriers ask for, and why does it matter?",
    "Most carriers ask you to provide a range of mileage driven per day such as 0-50, "
    "50-200, or 200 or more, and the typical daily radius affects the policy premium. "
    "Carriers consider it lower risk if vehicles are driven locally rather than "
    "long-distance, since there is less opportunity for an accident. If it is common "
    "practice for the vehicles to be driven more than 100 or 200 miles per day, disclose "
    "that to the underwriter for proper rating; with commercial trucks hauling goods or "
    "cargo there may also be state filings or specialized coverage such as cargo coverage "
    "required.",
    ["c0028"], CA, "numeric"))

# ---------------- c0029 ----------------
add(make(
    "What is Garagekeepers insurance?",
    "Garagekeepers is a type of insurance policy designed to protect businesses that deal "
    "with automobiles left in their care by a customer for service or repair. It provides "
    "coverage for damage to a customer's vehicle that occurs while the vehicle is in the "
    "care, custody, and control of the business. It is important for businesses such as "
    "auto repair shops, car dealerships, valet parking services, and towing services.",
    ["c0028", "c0029"], CA, "definition"))

add(make(
    "Give me some claim examples that would fall under Garagekeepers.",
    "Three typical examples are collision damage, theft, and fire damage. A customer brings "
    "their car to a garage for repairs and while it is parked there another vehicle crashes "
    "into it and causes significant damage. A car is left at the garage for an extended "
    "period and someone breaks into the garage and steals it. Or a car is parked in the "
    "garage when a fire breaks out and causes extensive damage to the garage and the car.",
    ["c0029"], CA, "scenario"))

add(make(
    "What valuation form is normally used on a Garagekeepers policy?",
    "The most common type of coverage valuation form written under Garagekeepers policies "
    "is Actual Cash Value, or ACV. That means a customer's damaged vehicle is settled on an "
    "actual cash value basis rather than replacement cost.",
    ["c0029"], CA, "definition"))

add(make(
    "What is the difference between Garagekeepers Direct Primary and Direct Excess coverage?",
    "Direct Primary coverage provides coverage for damage to a customer's vehicle "
    "regardless of fault, so the insured's policy responds first. Direct Excess coverage "
    "provides coverage only in excess of the customer's own insurance, so the customer's "
    "policy pays first and the Garagekeepers policy sits above it. Both differ from "
    "Garagekeepers Liability coverage, which only responds to damage caused by the insured's "
    "negligence.",
    ["c0029", "c0030"], CA, "compare"))

# ---------------- c0030 ----------------
add(make(
    "What does On-Hook coverage do on a Garagekeepers policy?",
    "On-Hook coverage covers damage to a customer's vehicle while it is being towed by the "
    "insured's vehicle. It sits alongside related extensions such as Off-Premises coverage, "
    "which covers damage occurring off the insured's premises, and Storage Location "
    "coverage, which covers damage occurring while the vehicle is stored at the insured's "
    "storage location.",
    ["c0030"], CA, "endorsement"))

add(make(
    "What is Bailee coverage in the Garagekeepers context?",
    "Bailee coverage covers damage to a customer's vehicle while it is in the insured's "
    "care, custody, or control. It is the Garagekeepers coverage that responds to property "
    "the business is holding for someone else rather than property the business owns.",
    ["c0030"], CA, "definition"))

add(make(
    "What are the Garagekeepers coverage symbols for comprehensive, specified causes of loss, fire and theft, and collision?",
    "Coverage Symbol 21 is Comprehensive Coverage, for loss or damage caused by fire, "
    "theft, vandalism, and other perils not excluded in the policy. Symbol 22 is Specific "
    "Causes of Loss Coverage, for loss or damage caused by specifically named perils such "
    "as fire, theft, and collision. Symbol 23 is Fire and Theft Coverage, which does not "
    "cover collision or other causes of loss. Symbol 24 is Collision Coverage, for loss or "
    "damage caused by collision regardless of fault. Coverage symbols can vary depending on "
    "the insurance company, but these are the most common.",
    ["c0030"], CA, "numeric"))

# ---------------- c0031 ----------------
add(make(
    "Which Garagekeepers coverage symbol is Legal Liability, and what does it cover?",
    "Coverage Symbol 25 is Garagekeepers Legal Liability, which provides coverage for "
    "damage to a customer's vehicle while it is in the insured's care, custody, or control. "
    "Symbol 27 is the Legal Liability Direct Excess version, which provides excess coverage "
    "over the customer's own insurance policy for that same exposure.",
    ["c0030", "c0031"], CA, "numeric"))

add(make(
    "What is the difference between coverage symbol 26 and coverage symbol 28?",
    "Symbol 26 is Garagekeepers Direct Primary, which provides primary coverage for damage "
    "to a customer's vehicle regardless of fault. Symbol 28 is Garagekeepers Legal "
    "Liability Direct Primary, which provides primary coverage but only if the customer "
    "does not have their own insurance policy. So 26 responds first in all cases, while 28 "
    "responds first only where the customer is uninsured.",
    ["c0031"], CA, "compare"))

add(make(
    "What does Garagekeepers symbol 29 cover?",
    "Coverage Symbol 29 is Garagekeepers Legal Liability Dealers Physical Damage, which "
    "provides coverage for damage to the insured's own vehicles while in the insured's "
    "care, custody, or control. It is the one symbol in the series aimed at the dealer's "
    "own inventory rather than a customer's vehicle.",
    ["c0031"], CA, "numeric"))

# ---------------- c0032 ----------------
add(make(
    "What does an underwriter look at to rate a Garagekeepers risk?",
    "The primary rating exposures are the type of business, including the type of vehicles "
    "stored or serviced such as passenger cars, trucks, or motorcycles; the location of the "
    "garage, since that affects the risk of theft or damage to the stored vehicles; the "
    "safety and security measures in place, such as security cameras, alarms, or security "
    "personnel; and the value of the vehicles stored or serviced, which drives the premium "
    "charged.",
    ["c0032"], CA, "workflow"))

add(make(
    "How do I figure out what Garagekeepers limit a repair shop needs?",
    "The maximum value of the vehicles stored at the insured's location at one time "
    "determines the limit amount required. For example, if a car repair shop can service up "
    "to 6 vehicles at one time and the average value of each vehicle is estimated around "
    "$50,000, the insured would need a limit of $300,000, which is $50,000 multiplied by 6.",
    ["c0032"], CA, "numeric"))

# ---------------- c0033 ----------------
add(make(
    "What vehicle and driver details do I need to collect before submitting a commercial auto account?",
    "For vehicles you need a complete list including year, make, model, VIN, value, "
    "garaging location, radius driven, confirmation of any attached equipment, and vehicle "
    "use. For drivers you need a complete list including full name, date of birth, driver's "
    "license number, and the state they are licensed in. You also need business details "
    "such as legal name, mailing address, physical location address if different, phone, "
    "email, and the date the business was established, along with the business type and "
    "operations.",
    ["c0033"], CA, "workflow"))

add(make(
    "Do I need actual MVR copies to quote commercial auto?",
    "No, copies of MVRs are not mandatory for quoting, but you should ask the client "
    "whether they check MVRs. If they do not, you may want to run them with a third-party "
    "platform so you are not submitting ineligible drivers to the carrier, such as drivers "
    "under the age of 21 or drivers with more than 3 moving violations in 3 years.",
    ["c0033"], CA, "workflow"))

add(make(
    "What coverage questions should I confirm with the client before quoting commercial auto?",
    "Confirm the policy limits required or requested, the deductibles, and whether all "
    "vehicles require full coverage. Confirm whether the garaging location differs from the "
    "business location, and whether the client rents vehicles or has personal vehicles used "
    "by owners or employees for business purposes that are not owned by the business, in "
    "which case Hired and Non-Owned coverage should be added. You also need confirmation of "
    "how vehicles are titled, any personal use, any Loss Payees, and any other Additional "
    "Insureds, Waivers, or special wording or endorsements.",
    ["c0033"], CA, "workflow"))

# ---------------- c0034 ----------------
add(make(
    "Which ACORD form is the commercial auto application?",
    "The ACORD form used for auto insurance is the ACORD 127, the Business Auto Section. It "
    "is part of the ACORD Commercial Insurance Forms and is designed to capture the named "
    "insured, the covered vehicles, policy coverages, limits, and other information "
    "pertaining to the commercial auto policy. Most agency management systems support the "
    "ACORD 127 and it should be generated from the system directly, and you should note any "
    "additional coverages you want added, such as Loan/Lease Gap or Rental Reimbursement, "
    "in the description.",
    ["c0034"], CA, "form"))

add(make(
    "I'm submitting a used car dealership. Is the ACORD 127 the right application?",
    "No, a separate ACORD 138 application is used for Garage and Dealers submissions, and "
    "it is likely to require a supplemental application as well. The ACORD 127 is the "
    "general business auto application; depending on the industry or vehicle use you may "
    "need a supplemental form on top of whichever application applies.",
    ["c0034"], CA, "form"))

add(make(
    "If the client is renting vehicles or lienholders are involved, what coverages should I be adding?",
    "If the client rents vehicles, or owners and employees use personal vehicles for "
    "business purposes that the business does not own, make sure Hired and Non-Owned "
    "coverage is added. If there are any Loss Payees or lienholders on any of the vehicles, "
    "Loan/Lease Gap coverage should be considered. You should also ask whether Towing/Labor "
    "or Rental Reimbursement should be added and whether the client hauls any goods "
    "requiring Cargo coverage.",
    ["c0033", "c0034"], CA, "scenario"))

# ---------------- c0035 ----------------
add(make(
    "How many years of loss runs do I need for a commercial auto submission, and what if the client can't get them?",
    "Three to five years of loss runs should be obtained and included in your submission to "
    "an underwriter. On a renewal where your agency already wrote the coverage you can pull "
    "them from the carrier website or email the underwriter. On new business you can ask "
    "the client to obtain copies from their current agent, create a Loss Run Request letter "
    "for client signature to send to the previous carrier, or ask whether underwriting will "
    "accept a No Known Loss Letter if the client cannot obtain loss runs in time and has "
    "verbally confirmed no prior losses.",
    ["c0034", "c0035"], CA, "workflow"))

add(make(
    "There's an open claim on the loss run. What should I do before I send the submission?",
    "Review the loss runs before sending them, because an open claim will likely mean "
    "higher pricing or a carrier refusing to quote altogether. Contact the claim's adjuster "
    "to find out the details of the incident, the status of the open claim, and when they "
    "expect it to resolve. Then discuss the open claim with the client to get their "
    "perspective and ask whether any additional risk management policies have been put in "
    "place to avoid similar claims, since that information goes a long way with an "
    "underwriter and gives you the best chance for competitive pricing.",
    ["c0035"], CA, "workflow"))

add(make(
    "What if a brand new business has no loss runs at all?",
    "Loss runs may not be available if it is a newly formed business entity or if the "
    "client has not previously had the need for coverage. In that case you simply note this "
    "fact to the underwriter in your submission rather than chasing documents that do not "
    "exist.",
    ["c0035"], CA, "scenario"))

# ---------------- c0036 ----------------
add(make(
    "Can I write commercial auto as a monoline policy?",
    "Commercial Auto is generally quoted monoline on a stand-alone policy, but many carrier "
    "appetites will not approve quoting auto coverage without another line of business "
    "along with it. Auto is one of the highest risk policies for claims and the carrier is "
    "not likely to collect enough premium to cover a loss on its own, so they want other "
    "lines on the account for profitability. Begin quoting auto with any carrier who writes "
    "the client's other lines; if there are none, or that carrier declines the auto, you "
    "will have to find a carrier such as Progressive that quotes monoline or submit to a "
    "wholesaler to access other markets.",
    ["c0036"], CA, "compare"))

add(make(
    "What are the steps in the marketing process for a commercial auto submission?",
    "Once you have gathered all the underwriting data required from the client or carrier, "
    "the marketing process has three steps: create a marketing strategy, market the "
    "submission to the carrier, and review and compare the quotes you receive. The strategy "
    "step is where you decide which carriers to approach, starting with any carrier already "
    "writing the client's other lines of business.",
    ["c0036"], CA, "workflow"))

# ---------------- c0037 ----------------
add(make(
    "When do I send a commercial auto submission to an underwriter instead of rating it online?",
    "Commercial Auto is generally rated online, but if you have a specialized industry or a "
    "large fleet of vehicles, meaning more than 10, you can submit it to an underwriter for "
    "quoting. When you send it to an underwriter, include the ACORD 125 and 127, loss runs "
    "covering 5 years if available, and submission details and a cover note in the body of "
    "your email describing the risk, their operations, services provided, the reason the "
    "coverage is needed, target pricing, and any claim details.",
    ["c0037"], CA, "workflow"))

add(make(
    "Other than price, what should I compare across commercial auto quotes?",
    "Compare the coverage limits and note any differences, compare the deductible amounts, "
    "and read the scheduled list of endorsements for exclusions, asking for copies of any "
    "exclusion endorsement forms you do not recognize or that sound like they exclude a "
    "driver or certain business operations. Also review special coverages and endorsements "
    "to ensure the quotes match, since one carrier may offer something like Loan/Lease Gap "
    "coverage that the other does not.",
    ["c0037"], CA, "compare"))

add(make(
    "Why should I check whether a quote has already rated the MVRs?",
    "Because if the quote has not already rated for the drivers listed on the policy, the "
    "premium will likely increase if any of those drivers have moving violations. Some "
    "carriers, specifically Progressive, will not run MVRs until coverage is ordered, or "
    "will require you to specifically request them to be ordered prior to binding, so the "
    "number you are showing the client may not be final.",
    ["c0037"], CA, "scenario"))

add(make(
    "Why keep a record of every carrier I submitted a commercial auto account to?",
    "Keep a record of any and all carriers you submit to inside your agency management "
    "system both for submission tracking purposes and for future reference, so you can show "
    "the client a complete list of your marketing efforts.",
    ["c0037"], CA, "workflow"))

# ---------------- c0038 ----------------
add(make(
    "Walk me through the best practices for binding a commercial auto policy.",
    "Confirm the effective date for binding, then review for accuracy all policy terms, "
    "coverages, limits, deductibles, and the policy form to be bound. Review any carrier "
    "quote subjectivities required to bind, such as MVRs being run prior to binding. "
    "Prepare and send for client signature all necessary documents, including ACORD "
    "applications and any supplemental applications. Then request coverage to be bound with "
    "the carrier by email, including all applicable signed documents and applications, and "
    "confirm billing, as most carriers will offer direct bill on an installment basis.",
    ["c0038"], CA, "workflow"))

add(make(
    "How long does it take to receive the issued policy from the carrier?",
    "Electronic copies are normally emailed to you by the carrier, but they are not "
    "automatically issued and can take 7 to 30 days before you receive them. Once it "
    "arrives you thoroughly review the policy for accuracy against the bound quote or "
    "binder information before anything else.",
    ["c0038"], CA, "numeric"))

add(make(
    "What is policy administration on a commercial auto account?",
    "Policy administration is the step after coverage has been bound and the carrier has "
    "received all required signed documentation. It covers receiving the policy from the "
    "carrier, checking the policy for accuracy against the bound quote or binder, updating "
    "your agency management system, and sending the policy to the insured. Commercial auto "
    "policies commonly download into the agency management system, but you should still "
    "review the policy header to confirm all information downloaded as bound, and once you "
    "have confirmed accuracy, send the policy to the client electronically and attach the "
    "record of sending to the system.",
    ["c0038", "c0039"], CA, "workflow"))

# ---------------- c0039 ----------------
add(make(
    "Which ACORD form is used for a commercial auto certificate of insurance?",
    "Proof of insurance for Commercial Auto is always issued on the ACORD 25 form. You "
    "generate it once the agency management system has been updated, and it can be sent to "
    "third parties as required or requested.",
    ["c0039"], CA, "form"))

add(make(
    "What do I need to check on the ACORD 25 so it actually evidences full coverage?",
    "Check the box for Comp and Collision and include the deductible amount, which is what "
    "evidences full coverage. Also check the correct description matching the coverage "
    "symbol on the policy, such as Any Auto or Scheduled Autos, and check the boxes for "
    "Hired and Non-Owned coverage if they apply. Any special waiver, additional insured, or "
    "other wording goes in the Description of Operations box.",
    ["c0039"], CA, "form"))

add(make(
    "What's the difference between the location address and the mailing address on a certificate?",
    "The location address on the certificate is not the mailing address; it should evidence "
    "the location to which coverage applies. Similarly, the insurer information should be "
    "the underwriting company and not the parent name of the carrier, and the NAIC number "
    "shown must match that underwriting company.",
    ["c0039"], CA, "form"))

# ---------------- c0040 ----------------
add(make(
    "What is an endorsement and how do I process one on a commercial auto policy?",
    "An endorsement is a written document issued by the insurance carrier that modifies or "
    "adds specific terms, coverages, or conditions to the original policy, and mid-term "
    "endorsements are common on auto because drivers and vehicles change. Receive the "
    "request from the client, then email the endorsement request to the underwriter "
    "including the effective date of the change, or rate the endorsement online if "
    "available. Follow up with the carrier on status if it is not received within 30 days "
    "or is unavailable on the carrier portal, check it for accuracy, update the agency "
    "management system including any necessary billing, and send the endorsement to the "
    "client with an explanation of what changed, including premium changes if applicable.",
    ["c0040"], CA, "endorsement"))

add(make(
    "When should I start the renewal process on a commercial auto policy?",
    "The renewal process for Commercial Auto policies should be started within 60 to 90 "
    "days of policy expiration. In that window you obtain and evaluate 5 years of loss "
    "history if available, follow up with the adjuster on any open claims so you can give "
    "underwriters the status, obtain updates from the client on all primary rating "
    "exposures such as drivers, vehicles, and vehicle use, prepare the required ACORD and "
    "supplemental applications with updated exposures, send the renewal submission to the "
    "underwriter to begin negotiating terms, and then present and discuss the renewal terms "
    "with the client.",
    ["c0040"], CA, "workflow"))

# ---------------- c0042 ----------------
add(make(
    "What is Crime Liability insurance?",
    "Crime Liability Insurance is a type of policy that provides coverage for losses "
    "resulting from criminal activities such as theft, embezzlement, forgery, or fraud. It "
    "protects an organization or individual from financial losses that may result from "
    "criminal activities committed by employees, third-party vendors, or other individuals. "
    "Typical triggers include a clothing store discovering a significant amount of inventory "
    "stolen, or a restaurant discovering inventory or equipment gone or money taken from the "
    "business bank account.",
    ["c0042"], CR, "definition"))

add(make(
    "Does crime coverage pay for anything beyond the money that was actually stolen?",
    "Yes. Crime insurance goes beyond safeguarding against direct losses and also supports "
    "the business in the aftermath of a crime. These policies often cover the expenses "
    "related to investigating and resolving criminal incidents, such as hiring outside "
    "consultants, legal fees, and other investigation costs, and crime liability insurance "
    "can also step in to cover lost income so the business can stay afloat.",
    ["c0042"], CR, "scenario"))

# ---------------- c0043 ----------------
add(make(
    "Which types of business most need Crime insurance?",
    "Retail stores dealing in high volumes of cash and valuable inventory, restaurants and "
    "bars that handle cash, and financial institutions such as banks and credit unions that "
    "handle large amounts of money and sensitive financial data are all strong candidates. "
    "So are jewelry stores and art galleries dealing in high-value items, hotels and "
    "hospitality businesses that handle guests' belongings and credit card information, "
    "nonprofits handling donations and funds, and manufacturing and warehousing facilities "
    "holding valuable raw materials, finished products, and machinery. Broadly, any business "
    "with an exposure for theft of money, items of value, inventory, or equipment should "
    "carry some form of Crime Liability insurance.",
    ["c0043"], CR, "scenario"))

add(make(
    "Is a Crime policy a property policy or a liability policy?",
    "Crime policies are unique in that they seamlessly combine elements of both property and "
    "liability policy forms. On the property side, the type of valuation form comes into "
    "play, with options of Basic, Broad, or Special forms. On the liability side, coverage "
    "is typically provided on either a claims-made or an occurrence form.",
    ["c0043", "c0044"], CR, "compare"))

add(make(
    "What does the valuation form on a Crime policy actually control?",
    "The valuation form type determines the types of perils covered under the policy, as "
    "well as how the carrier will calculate the value and payment for losses of stolen or "
    "lost items, cash, securities, or other tangible assets. The three options are Basic, "
    "Broad, and Special.",
    ["c0043", "c0044"], CR, "definition"))

# ---------------- c0044 ----------------
add(make(
    "What is Basic valuation on a Crime policy?",
    "Basic Valuation is Actual Cash Value, or ACV. It provides coverage for stolen or lost "
    "property based on its current market value at the time of the loss, considering "
    "depreciation. The payout is the current value of the property, taking into account any "
    "wear and tear or reduction in value over time.",
    ["c0044"], CR, "definition"))

add(make(
    "Broad versus Special valuation on a Crime policy: which is better for the client?",
    "Special Valuation is the better coverage. Broad Valuation offers a higher level of "
    "coverage than Basic, adding the option to pay the cost of repair or replacement without "
    "accounting for depreciation if that is less than the current market value, so the "
    "insured receives either the actual cash value or the cost of replacement or repair, "
    "whichever is less. Special Valuation is replacement cost valuation: it reimburses the "
    "insured for the actual cost of repairing or replacing the stolen or lost property "
    "without deducting depreciation, restoring the property to its pre-loss condition, and "
    "it is the most comprehensive and best coverage option.",
    ["c0044"], CR, "compare"))

add(make(
    "Are Crime policies written occurrence or claims-made?",
    "Most Crime policies are written on an Occurrence form, but carriers are beginning to "
    "write on a Claims-Made form more frequently to limit the insurer's exposure to "
    "potential losses. Because both are in the market, it is important to check the policy "
    "to determine which form the Crime policy is written on, both for claim purposes and for "
    "rewriting coverage at a later date.",
    ["c0044", "c0045"], CR, "compare"))

# ---------------- c0045 ----------------
add(make(
    "What is a retroactive date and how does prior acts coverage relate to it?",
    "A retroactive date is the earliest date for which a wrongful act is covered under the "
    "policy. Prior Acts Coverage, also known as nose coverage, is an endorsement that "
    "provides coverage for claims arising from wrongful acts that occurred before the "
    "policy's inception date but were not known at the time the policy was issued. Prior "
    "acts coverage may carry a date, the same as retroactive coverage, or it may be "
    "open-ended to include any unknown incidents prior to policy inception.",
    ["c0045"], CR, "endorsement"))

add(make(
    "What does the Third-Party Coverage endorsement do?",
    "The Third-Party Coverage endorsement extends the policy's coverage to include claims "
    "made by non-employees, such as customers or vendors, alleging harassment or "
    "discrimination. Separately, an Additional Insured is not common on Crime policies but "
    "can be required from time to time.",
    ["c0045"], CR, "endorsement"))

add(make(
    "How does claims-made wording differ from occurrence wording?",
    "Claims-made wording covers claims made during the policy period, regardless of when the "
    "wrongful act occurred. Occurrence-based policies instead cover claims arising from "
    "incidents that occur during the policy period, regardless of when the claim is made. "
    "That distinction is why a claims-made policy also needs attention to its retroactive "
    "date and whether prior acts coverage is in place.",
    ["c0045"], CR, "compare"))

# ---------------- c0046 ----------------
add(make(
    "What is the most commonly purchased crime coverage?",
    "Employee Theft is the most commonly purchased crime coverage, and it can be bought as a "
    "stand-alone policy or added as an endorsement to a Business Owners Policy, or BOP. The "
    "losses covered by Employee Dishonesty coverage include theft, forgery, embezzlement, "
    "fraud, and other dishonest acts committed by employees, and the coverage typically "
    "extends both to losses at the insured's premises and to losses occurring away from the "
    "premises, such as during business travel or while performing off-site work.",
    ["c0045", "c0046"], CR, "definition"))

add(make(
    "Someone emailed our bookkeeper pretending to be the CEO and she wired money out of the account. Which crime coverage responds?",
    "That is Funds Transfer Fraud, which protects against losses due to fraudulent or "
    "unauthorized instructions to transfer funds from a bank account. This coverage is "
    "becoming more important with the increase in fraudulent scams. It is distinct from "
    "Computer Fraud, which gives coverage for losses due to unauthorized access or "
    "fraudulent activities to a computer system or network.",
    ["c0046"], CR, "scenario"))

add(make(
    "What is the difference between Money and Securities coverage and Robbery and Safe Burglary coverage?",
    "Money and Securities coverage protects against losses due to theft, disappearance, or "
    "destruction of money or securities while on the insured's premises or in transit. "
    "Robbery and Safe Burglary coverage is narrower and protects specifically against losses "
    "due to robbery or safe burglary of money or securities.",
    ["c0046"], CR, "compare"))

add(make(
    "Does a Crime policy cover extortion or a kidnapping?",
    "Those are two separate coverages that can be included on a Crime policy. Extortion "
    "coverage protects against losses due to threats of bodily harm, property damage, or "
    "business interruption made to an insured, its employees, or its customers. Kidnap and "
    "Ransom coverage protects against losses due to the kidnapping or abduction of an "
    "insured's employees or their family members, and the payment of ransom or other related "
    "expenses. Forgery or Alteration coverage, which applies to checks, drafts, promissory "
    "notes, or similar instruments, is another listed option.",
    ["c0046"], CR, "definition"))

# ---------------- c0047 ----------------
add(make(
    "When is crime coverage written as a bond instead of a policy?",
    "Crime coverage can also be written as bonds, specifically for ERISA 401(k) coverage and "
    "3rd Party Crime coverage. These bonds are written as legally binding agreements to "
    "guarantee financial compensation if certain covered losses occur, which offers a higher "
    "level of assurance and security compared to regular insurance policies and gives "
    "confidence to regulators, clients, and stakeholders. They are often required by "
    "regulations to ensure compliance with the law.",
    ["c0046", "c0047"], CR, "compare"))

add(make(
    "What is the purpose of an ERISA bond?",
    "An ERISA bond is a requirement under the Employee Retirement Income Security Act and "
    "serves as a protective measure for the assets held within employee benefit plans such "
    "as 401(k) plans. It ensures that plan sponsors and fiduciaries act responsibly and "
    "ethically when managing employees' retirement funds, and if any fraudulent or dishonest "
    "acts occur that cause losses to the plan, the bond provides financial coverage to "
    "reimburse the affected participants.",
    ["c0047"], CR, "definition"))

# ---------------- c0048 ----------------
add(make(
    "We outsource our IT to a managed services provider. Can a crime bond cover that exposure?",
    "Yes. For companies that outsource their IT services, a 3rd Party Crime Bond would "
    "extend coverage to potential criminal actions or data breaches caused by external IT "
    "service providers. The same logic applies to any third-party vendors or contractors who "
    "have access to the company's premises or sensitive data.",
    ["c0048"], CR, "scenario"))

add(make(
    "A residential cleaning company is worried their crew will be accused of stealing from a customer's home. What would cover that?",
    "A 3rd Party Crime Bond, also known as a Fidelity bond, fits that exposure. It protects "
    "against losses resulting from dishonest acts committed by employees of a company, as "
    "well as losses due to theft or fraud by outside parties who have access to the insured's "
    "premises or assets. The training material gives this exact case: a residential cleaning "
    "contractor who wants coverage for employees while cleaning residential homes in the "
    "event they are accused of stealing money or property.",
    ["c0048"], CR, "scenario"))

# ---------------- c0049 ----------------
add(make(
    "What crime limits should I expect on a package policy versus a stand-alone crime policy?",
    "If crime is written on a package, the limits offered generally range from $5,000 to "
    "$100,000, and not all crime coverages will be included when endorsed onto a package; "
    "the typical coverages are Employee Dishonesty and Forgery or Alteration only. If "
    "written on a stand-alone policy, or included with other management liability coverages, "
    "limits start around $100,000 and run considerably higher, and the policy will generally "
    "include most or all crime coverages. Limits are set based on the specific needs and risk "
    "exposures of the insured, so companies with higher-value assets or substantial cash "
    "handling require higher limits.",
    ["c0049"], CR, "numeric"))

add(make(
    "Is crime coverage always watered down when it's packaged?",
    "Generally yes, but there is an exception. Crime coverage will be limited when included "
    "in package policies compared to a stand-alone policy, with lower limits, fewer types of "
    "claims covered, and more exclusions. The exception is when crime is included on other "
    "management liability policies, such as when it is packaged together with EPLI, D&O, "
    "Cyber and Professional Liability. Because those management liability coverages are "
    "generally written on specialized policy forms, the crime coverage will still be "
    "broadened.",
    ["c0049"], CR, "compare"))

add(make(
    "What deductibles are typical on a Crime policy?",
    "It is common for Crime to have deductibles ranging from $500 to $5,000, which can be "
    "higher or lower depending on the industry and claim history of the account. The "
    "deductible will also vary depending on the limits used and whether the crime coverage "
    "is included on a BOP or written stand-alone. Limits themselves generally show as a flat "
    "limit for each coverage on the policy.",
    ["c0049"], CR, "numeric"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

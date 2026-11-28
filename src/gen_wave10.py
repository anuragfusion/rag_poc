import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make

WAVE = "10"
CP = "Commercial Property"
SB = "Surety Bonds"
R = []
add = R.append

# ---------------- c0225 ----------------
add(make(
    "What is an endorsement on a commercial property policy?",
    "An endorsement is an individual form attached at the end of the insuring agreement that adds, excludes, or amends coverage on the policy. Common examples include Mortgagee or Loss Payee endorsements, and exclusions for specific types of loss such as Flood, Earthquake, or Riots.",
    ["c0225"], CP, "endorsement"))

add(make(
    "What are the characteristics I need to look at to interpret a property coverage correctly?",
    "Each property coverage carries five individual characteristics you have to read together. The Policy Form Type, also called the Covered Cause of Loss, determines which perils are covered for that coverage. The Limit sets the maximum the carrier will pay in the event of a loss, and the Deductible is the amount the insured must contribute to a claim before or after the carrier makes payment. The Valuation Method determines how the property's value is assessed at the time of loss, and Co-Insurance is a clause that helps ensure the business is valuing its insured property correctly rather than underinsuring it for a lower premium.",
    ["c0225"], CP, "definition"))

add(make(
    "What do the three main commercial property policy form types do?",
    "The three main policy form types are Basic, Broad, and Special, and they dictate the range and types of perils that will be covered for a given coverage. They are also referred to as Covered Causes of Loss. Reading the form type is essential because it is what determines which perils respond under that particular coverage.",
    ["c0225", "c0226"], CP, "compare"))

# ---------------- c0226 ----------------
add(make(
    "What is the difference between Basic Form and Broad Form property coverage?",
    "Both are named-peril forms, but the Broad Form covers everything in the Basic Form plus additional perils. The Basic Form Policy provides coverage for a specific list of perils, typically fire, lightning, windstorm or hail, explosion, smoke, and vandalism; if it is not listed, it is not covered. The Broad Form adds perils such as burglary and theft, falling objects like tree branches, weight of snow, ice or sleet, accidental water discharge such as from a sprinkler system, and breakage of glass, and the same rule applies that if it is not mentioned it is not covered. Basic suits a business whose main concerns are those specific perils or that wants a more budget-friendly option, while Broad is a middle-of-the-road option for a budget-conscious business that needs wider coverage.",
    ["c0226"], CP, "compare"))

add(make(
    "What is typically excluded on a Special Form property policy?",
    "The Special Form operates on an open-perils basis, meaning it covers all causes of loss except those specifically excluded, so the exclusions are what define the coverage. Typical exclusions are earthquakes, flooding, acts of war, nuclear hazard, and intentional acts by the insured. Everything not on that exclusion list is covered, which is why the Special Form is described as the best and most comprehensive policy form.",
    ["c0226"], CP, "exclusion"))

add(make(
    "My client has several different types of assets at a location with a mix of risks. Which policy form should I be quoting?",
    "The Special Form Policy is the one to quote. It is ideal for businesses looking for the most comprehensive coverage available and is particularly suitable for businesses with diverse assets or those located in areas with varied risks. Because it is written on an open-perils basis, it covers all causes of loss except those specifically excluded, rather than only the perils that happen to be listed.",
    ["c0226"], CP, "scenario"))

# ---------------- c0227 ----------------
add(make(
    "Where in the policy do I look to find out which policy form type applies?",
    "Flip to the Insuring Agreement section of the policy. That is the section where the fine print and detailed wording of the policy form begins, and it is where you identify the policy form type.",
    ["c0227"], CP, "workflow"))

add(make(
    "If a policy has a $500 deductible and the damage is $10,000, what does the carrier pay?",
    "The carrier pays $9,500. The deductible is the amount the insured agrees to pay in the event of a claim before the carrier makes payment, so the insured is responsible for the first $500 and the insurance covers the remainder of the $10,000 loss. It is a way of sharing the cost of a claim between the insured and the carrier.",
    ["c0227"], CP, "numeric"))

add(make(
    "Can different deductibles apply to different property coverages on the same policy?",
    "Yes. Different deductibles can apply for each property coverage type, and they can be represented in more than one way: as a flat amount, as a percentage of the limit, or as a specified time period, usually a number of hours.",
    ["c0227"], CP, "definition"))

add(make(
    "What does valuation mean on a commercial property policy, and can more than one apply?",
    "Valuation refers to how the value of the property is determined. It is not only the method used to calculate the proper limit for each coverage, it also affects the calculation of the claim payout. There are four main valuation methods, and more than one valuation type can apply on a single property policy because a valuation method is assigned based on the property coverage type.",
    ["c0227"], CP, "definition"))

# ---------------- c0228 ----------------
add(make(
    "What is the difference between Actual Cash Value and Replacement Cost valuation?",
    "Actual Cash Value (ACV) values the property by taking the cost to fully repair or replace it with the same or similar materials less the cost of depreciation, so it reflects the value of the property in its actual condition at the time of loss. Replacement Cost (RC) values the property at the full cost to repair or replace it with the same or similar materials, with no deduction for depreciation. Replacement Cost is the most recommended valuation of the two.",
    ["c0228"], CP, "compare"))

add(make(
    "What is Agreed Amount valuation?",
    "Agreed Amount (AA) means the value of the property is agreed between the carrier and the insured before coverage is bound. It is a set value that applies regardless of changes in the property's value over time.",
    ["c0228"], CP, "definition"))

add(make(
    "Which valuation method is used for Business Income, and what does it mean?",
    "Business Income uses Actual Loss Sustained (ALS) valuation, and it is the only coverage that uses it. Under ALS the carrier reimburses the actual financial loss amount the business sustains during the claim or interruption, rather than a value calculated from the property itself.",
    ["c0228"], CP, "definition"))

add(make(
    "Why do carriers put a coinsurance clause on a property policy at all?",
    "Coinsurance is a safeguard mechanism that promotes transparency and helps prevent situations where policyholders, intentionally or unintentionally, underinsure their assets in order to save on premium cost. It is typically expressed as a percentage agreed upon when the policy is purchased, and that percentage represents the minimum amount of the property value or limit the business must insure.",
    ["c0228"], CP, "definition"))

# ---------------- c0229 (different angles from wave_00) ----------------
add(make(
    "Where do I find the actual coinsurance penalty formula?",
    "The training material does not work the formula itself, but it tells you where to find it: the calculation appears under the co-insurance penalty clause section of any policy form. The carrier calculates the penalty and deducts it at the time of loss when the insured carried a limit below the agreed co-insurance value.",
    ["c0229"], CP, "workflow"))

add(make(
    "On a declarations page showing Agreed Value with a co-insurance percentage, what does that combination actually tell me?",
    "It tells you two separate things that both have to hold. The Agreed Value valuation means the carrier and insured settled on the property's value before binding, so the carrier will pay to fully replace or repair the property with the same or like materials up to the stated limit of insurance after the insured pays the deductible. The co-insurance percentage separately requires that the limit insured be within that percentage of the full replacement cost value of the building, and if it is not, the carrier applies a penalty at the time of loss.",
    ["c0229"], CP, "form"))

# ---------------- c0230 ----------------
add(make(
    "What are the six most common commercial property coverages covered in this course?",
    "The six are Building; Business Personal Property, also known as Contents or BPP; Business Income, sometimes called Business Interruption or BI; Equipment Breakdown; Scheduled Equipment; and Flood and Earthquake. Many other types of property coverage exist and each coverage carries its own limit based on the client's actual needs or the value of the property being insured, but these six are the most common and the most important to commit to memory.",
    ["c0230"], CP, "definition"))

add(make(
    "What exactly does Building coverage include?",
    "Building coverage protects the physical structure encompassing the main building and is the foundation of any Commercial Property policy. Carriers define it as any structures or other permanent fixtures attached to a building, such as walls, heating, ventilation and air conditioning (HVAC), roof, floors, and foundation. Each carrier may define Building a little differently, but it will generally include the physical structure itself and anything permanently attached.",
    ["c0230"], CP, "definition"))

add(make(
    "My client just rents their space and doesn't own the building. Do I still need to quote Building coverage?",
    "No. Building coverage should be included if a business owns a physical building, but if the business is merely renting the building or space and does not own it, this coverage is not required.",
    ["c0230"], CP, "scenario"))

# ---------------- c0231 ----------------
add(make(
    "How should the Building limit be set?",
    "The Building limit should be the value to fully replace the building from the ground up, including all attached structures and fixtures and including labor. This figure can be hard to calculate when it is not provided, because buildings are made up of so many different materials such as wood, brick or concrete, as well as different material types for walls and floors.",
    ["c0231"], CP, "numeric"))

add(make(
    "The client has no expiring policy and no building value. How do I get a replacement cost figure to quote from?",
    "Use a carrier's replacement cost valuation tool. Carriers usually have a Replacement Cost Valuation tool inside their online quoting platform that calculates the figure after you answer some general questions, and Travelers Insurance Company is one such carrier. If you have no values provided and no current or expiring policy to reference, try quoting online with Travelers first to get a calculation of the proper value, then use that value for all your other quotes.",
    ["c0231"], CP, "workflow"))

add(make(
    "A building fire came to $30,000 in estimated repairs and the policy has a $5,000 deductible. What does the carrier send?",
    "The carrier would send a final claim payment of $25,000. The Building deductible is a flat amount the insured must contribute to each claim before receiving payment to repair after a loss, and the carrier or insured obtains estimates to repair the damage in order to make payment. The deductible is subtracted from the amount the carrier agrees to pay for the cost of repair before the check goes to the insured or to the third party performing the repairs.",
    ["c0231"], CP, "numeric"))

add(make(
    "How are Building deductibles usually structured?",
    "Building deductibles are typically a flat amount, such as $2,500, $5,000, or even $10,000, depending on the value of the building. The higher the value of the building, the higher the deductible will likely be.",
    ["c0231"], CP, "numeric"))

# ---------------- c0232 ----------------
add(make(
    "Which valuation forms can Building coverage be written on, and what coinsurance percentages show up?",
    "Building coverage can be written on any of three valuation forms: Actual Cash Value (ACV), Replacement Cost (RC), or Agreed Amount basis (AA). Co-insurance can apply to Building coverage, and where it applies it will likely reflect either 90% or 80%.",
    ["c0232"], CP, "numeric"))

add(make(
    "What is Business Personal Property coverage?",
    "Business Personal Property (BPP), also called Contents, refers to the physical moveable assets owned by a company other than the building itself. These items may include furniture, computers, supplies, equipment, inventory, and any other tangible property owned by the business. Contents coverage protects the business by paying for those items after covered losses such as fire, theft, or vandalism.",
    ["c0232"], CP, "definition"))

add(make(
    "My insured stores equipment that belongs to a customer. Is that covered under their Contents coverage?",
    "No. Business Personal Property or Contents coverage is only meant to cover property owned by the insured and is not intended to cover business personal property belonging to a third party. Where there is property that does not belong to the insured but that the insured is responsible for while it is on their premises, that is generally covered under Personal Property of Others, and the coverage must be added separately onto the policy or through endorsement.",
    ["c0232"], CP, "exclusion"))

add(make(
    "How do I get the right Business Personal Property limit out of a client?",
    "Add up the total value of all items the business owns other than the building. That value can only be provided by the client, and the way to get it is to ask them: if you had a fire that destroyed all of the contents the business owns inside the building, how much would it cost you to replace it?",
    ["c0232"], CP, "workflow"))

# ---------------- c0233 ----------------
add(make(
    "What deductible should I expect on Business Personal Property?",
    "The Business Personal Property deductible is a flat amount and usually matches the deductible that applies to the Building, where there is Building coverage. For example, if the policy carries a $5,000 deductible for the Building, it will likely carry the same deductible amount for losses to Business Personal Property.",
    ["c0233"], CP, "numeric"))

add(make(
    "Do valuation and coinsurance work the same way on Contents as on the Building?",
    "Largely yes. Contents coverage can be written on any of the same three valuation forms, Actual Cash Value (ACV), Replacement Cost (RC), or Agreed Amount basis (AA), and co-insurance can apply and will likely reflect either 90% or 80%. In practice, as with the deductible, the Business Personal Property valuation and co-insurance will be the same as what is on the Building coverage.",
    ["c0233"], CP, "compare"))

add(make(
    "A fire shuts a grocery store down for four weeks of repairs. What coverage pays for the lost sales?",
    "Business Income coverage, also known as Business Interruption coverage, responds. It focuses on the financial repercussions that arise when a covered cause of loss disrupts business operations, so in this example it reimburses the grocery store for the revenue it misses out on during the four weeks the store is closed while contractors repair it.",
    ["c0233"], CP, "scenario"))

# ---------------- c0234 ----------------
add(make(
    "What is the Period of Restoration under Business Income coverage?",
    "After the business re-opens it will likely have lost customers, so even though it is up and running the revenue is not what it was before the loss. The carrier also reimburses the difference in revenue until the business's revenue is back up to where it was prior to the loss, and that span is called the Period of Restoration. It is an important part of Business Income coverage because the carrier's obligation does not simply stop on the day the doors re-open.",
    ["c0234"], CP, "definition"))

add(make(
    "What is the difference between Business Income with and without Extra Expense?",
    "There are two forms of Business Income coverage: Business Income including Extra Expense, and Business Income without Extra Expense. Extra Expense covers any necessary extra expenses the business may incur because of a loss, such as temporary relocation, renting equipment, or temporary storage. Assess whether the business is likely to incur any of those expenses during a claim or shut-down period, and if so it is always best to quote Business Income including Extra Expense.",
    ["c0234"], CP, "compare"))

add(make(
    "How do I calculate a flat Business Income limit?",
    "Start with the total money the business makes, which is its gross income, then subtract the expenses the business would not have to spend during a temporary shut-down, such as utilities, payroll, or other operating expenses. Whatever net number remains should be the limit used. The alternative to a flat amount is writing the Business Income limit as a time period, an agreed number of months over which the carrier reimburses the actual lost income during the shut-down or period of restoration.",
    ["c0234"], CP, "workflow"))

# ---------------- c0235 ----------------
add(make(
    "How many months of Business Income do carriers typically write?",
    "12 months is the typical number of months a carrier will insure for Business Income. Where the limit is written as a time period rather than a flat amount, that is the agreed number of months over which the carrier will reimburse the actual amount of lost income during the shut-down or period of restoration.",
    ["c0235"], CP, "numeric"))

add(make(
    "Why doesn't the Business Income line on the dec page show a dollar deductible?",
    "Because the Business Income deductible is not a flat amount. It is typically a period of time such as 24 hours, 48 hours, or 72 hours, and it means the carrier will not begin to calculate reimbursement for lost revenue until that number of hours has passed after the loss. For the grocery store shut down by fire, a 72-hour deductible next to the Business Income limit means the carrier will not calculate or reimburse lost revenue for the first 72 hours after the claim occurs.",
    ["c0235"], CP, "numeric"))

add(make(
    "Does coinsurance apply to Business Income coverage?",
    "No. Business Income is different from the other property coverages in that co-insurance does not apply to it. It is also the only coverage that can be written on an Actual Loss Sustained (ALS) valuation basis, meaning the carrier pays the actual financial loss the business incurs, but only up to the specified number of months.",
    ["c0235"], CP, "exclusion"))

add(make(
    "What does Equipment Breakdown coverage cover?",
    "Equipment Breakdown covers mechanical breakdowns, electrical failures, and even operator errors. It encompasses various types of equipment such as heating and cooling systems, electrical panels, machinery, and computer systems. This coverage can also be referred to as Boiler and Machinery insurance.",
    ["c0235"], CP, "definition"))

# ---------------- c0236 ----------------
add(make(
    "How is the limit set for Equipment Breakdown?",
    "Equipment Breakdown limits are usually included in the Building limit, but they can sometimes be broken out to a separate limit. In the case of complex industrial operations, for example, the limit will be completely separate if the coverage is written on a stand-alone Boiler and Machinery policy.",
    ["c0236"], CP, "numeric"))

add(make(
    "Why is there no coinsurance on Equipment Breakdown?",
    "Co-insurance does not generally apply to Equipment Breakdown because the coverage focuses on the financial impact of sudden equipment failure and is not directly tied to the same type of property value calculations as Building or BPP coverage. Deductibles on Equipment Breakdown can usually match Building and BPP, and valuation can be written on Replacement Cost (RC), Actual Cash Value (ACV), or Agreed Amount (AA) basis, usually matching the Building and BPP.",
    ["c0236"], CP, "exclusion"))

add(make(
    "When do I schedule a piece of equipment instead of leaving it in BPP?",
    "Scheduled Equipment coverage is used instead of Business Personal Property for expensive equipment, usually where the value is higher than $5,000 or $10,000, depending on carrier guidelines. It is a specialized form covering specific types of high-value equipment or machinery that are important to business operations, and the limit is chosen based on the value of the item being insured. Deductibles can match Building and BPP but in most cases are lower, because a lower limit is being provided for a single piece of equipment.",
    ["c0236"], CP, "compare"))

add(make(
    "Does coinsurance apply to Scheduled Equipment?",
    "No, co-insurance does not generally apply to Scheduled Equipment. The limit applies to a single piece of equipment with the amounts agreed, so it is not directly tied to the same type of property value calculations as Building or BPP coverage. Valuation can still be written on Replacement Cost (RC), Actual Cash Value (ACV), or Agreed Amount (AA) basis.",
    ["c0236"], CP, "exclusion"))

# ---------------- c0237 ----------------
add(make(
    "How are flood and earthquake defined for commercial property purposes?",
    "Flood covers damage caused by a flood, which is defined as an excess of water on land that is typically dry, and it matters particularly for businesses in areas prone to flooding such as coastal regions or near rivers. Earthquake covers damage caused by an earthquake, defined as a sudden and violent shaking of the ground caused by the movement of tectonic plates, and it matters particularly for businesses in areas prone to earthquakes such as California or the Pacific Northwest.",
    ["c0237"], CP, "definition"))

add(make(
    "Client wants flood coverage on their property policy. How does that get placed?",
    "Flood and Earthquake are not typically included in a standard property policy; these perils are generally excluded but can be included when specifically requested. Depending on the location of the property and the zone it sits in, flood and earthquake coverage may have to be written on an individual policy, even though it is still a type of property insurance. In some cases coverage may not be available at all, or it may have to be placed through a special federal program such as the National Flood Insurance Program (NFIP).",
    ["c0237"], CP, "scenario"))

add(make(
    "What additional property coverages should I be checking for beyond the main ones?",
    "Some of the most common additional coverages are limited crime, trees, shrubs and fencing, business personal property of others, extended period of indemnity for business income, and utilities, among many others. Most carrier policy forms include a small sublimit for these, or they can be added or given an increased limit through a carrier coverage enhancement endorsement for a small charge. Reviewing the policy in full to understand what is and is not covered remains the most crucial step.",
    ["c0237"], CP, "endorsement"))

# ---------------- c0238 ----------------
add(make(
    "What are the main account management processes for a commercial property policy?",
    "There are three main processes across the lifecycle of a commercial property policy. First, understanding the required underwriting information for quoting. Second, completing ACORD applications, specifically the ACORD 140. Third, issuing Evidence of Property certificates on the ACORD 24, 27, and 28 forms.",
    ["c0238"], CP, "workflow"))

add(make(
    "What information do I need to collect before I can quote commercial property?",
    "You need the name of the entity or individual that legally owns or leases the location, the location address, and the business type such as manufacturing, retail, or restaurant. On the building itself, collect the year of construction, construction type such as frame, joisted-masonry or masonry non-combustible, square footage, number of stories, roof type, the year that plumbing, electrical systems and the roof were last updated, and the presence of any safety or protective features such as sprinklers or alarms. You also need the Building value, the BPP or contents value, and the Business Income value or gross revenue, plus the full names and addresses of any entity with a financial interest in the building or contents, meaning the Mortgagee or Loss Payee.",
    ["c0238"], CP, "workflow"))

add(make(
    "Which of the underwriting data points actually drive the premium?",
    "Three of the items on the quoting checklist are called out as primary rating factors that will affect the premium: the Building value, the BPP or contents value, and the Business Income value, which is the gross revenue. The remaining items, such as construction type, square footage, roof type, and protective features, are still required for underwriting but the three values are the primary rating factors.",
    ["c0238"], CP, "numeric"))

add(make(
    "Which ACORD application is used for commercial property?",
    "The ACORD 140 application is used primarily for commercial property coverage. It should be completed to the fullest extent, and you will notice that most of what it asks for matches the underwriting information gathered for quoting.",
    ["c0238"], CP, "form"))

# ---------------- c0239 ----------------
add(make(
    "The account has three locations. Do I complete one ACORD 140 or three?",
    "Complete an ACORD 140 for each location separately, because the limits and building characteristics used for underwriting will be different at each one. For multiple locations, number the Premise, meaning the location, to match the Premise used on the main ACORD 125 form. For multiple buildings at the same location, number the Building section at the top of the ACORD form to match the underwriting information for that building.",
    ["c0239"], CP, "form"))

add(make(
    "Why is property evidenced differently from liability?",
    "Liability coverage is always evidenced on an ACORD 25 and is referred to as a Certificate of Insurance. Property is completely different: it can be evidenced on three different ACORD forms, the ACORD 24, the ACORD 27, and the ACORD 28, and it is referred to as Evidence of Property Insurance, or EPI. Each of the three has its own purposes and situations in which it is used.",
    ["c0239"], CP, "compare"))

add(make(
    "When do I use an ACORD 24?",
    "The ACORD 24, the Certificate of Property Insurance, is used to provide evidence of property insurance coverage to a third party, typically requested by an outside organization or other interested party. It is most commonly used for interested parties such as landlords, vendors, clients, or anyone requesting evidence of coverage, and it is also used to evidence Inland Marine or Crime policies. It is not an insurance policy itself but serves as proof of coverage, and it is specifically not used for Lenders, Mortgagees, or Loss Payees.",
    ["c0239"], CP, "form"))

# ---------------- c0240 ----------------
add(make(
    "What is the ACORD 27 used for?",
    "The ACORD 27, Evidence of Property Insurance, is used to provide evidence of property insurance coverage for lenders, financial institutions, Mortgagees, and Loss Payees. Like the other evidence forms it is not an insurance policy itself but serves as proof of coverage.",
    ["c0240"], CP, "form"))

add(make(
    "What is the difference between a Mortgagee and a Loss Payee?",
    "A Mortgagee is a party with a financial interest in the property or equipment covered by the policy arising from a mortgage or loan agreement, and it applies to buildings only. A Loss Payee is an entity or individual named in the policy as having a financial interest in the insured property, and it usually applies to contents or equipment that is financed. A related term is Lenders Loss Payable, a provision stating that in the case of a covered loss any payment the carrier makes for that loss will also be made to the lender or mortgagee up to the amount owed on the loan.",
    ["c0240"], CP, "compare"))

add(make(
    "A bank emailed asking to be added as mortgagee and wants an evidence of property. What do I check first?",
    "Stop before issuing the certificate and review the existing property policy to see whether a Mortgagee, Lenders Loss Payee, or Loss Payee endorsement applies and lists that financial institution, or whether a blanket endorsement exists. Blanket wording is sometimes included inside an enhancement endorsement, so check there too. The bank will usually ask to be named as certificate holder as well as to be given the special wording of Mortgagee, Loss Payee, or Lenders Loss Payable.",
    ["c0240"], CP, "workflow"))

# ---------------- c0241 ----------------
add(make(
    "The lender isn't listed on the policy and there's no blanket wording. Can I just issue the ACORD 27?",
    "No. If you do not see an endorsement listing the financial institution, and there is no blanket wording automatically including them as loss payee where required by written contract, you must confirm with the producer or agency whether the policy should be endorsed to add the entity before you issue the certificate. This is imperative, because the entity has to be endorsed onto the policy for the rights of coverage or payment to extend to the lender in the event of a claim.",
    ["c0241"], CP, "workflow"))

add(make(
    "What coverage detail has to be shown when I issue an ACORD 27?",
    "You should evidence the major coverages with their full detail. For Building, show the valuation type, policy form type, co-insurance if applicable, limit, and deductible, and do the same for Business Personal Property or Contents. For Business Income, show the valuation type, policy form, limit, and deductible, and for Flood and Earthquake show the valuation type, policy form, limit, and deductible. Expect to type the valuation types, policy form, and co-insurance information manually on the master certificate set, because these generally will not pull over from the agency management system.",
    ["c0241"], CP, "form"))

add(make(
    "Walk me through finishing the ACORD 27 after the coverages are filled in.",
    "Check off the policy form type, the Covered Cause of Loss, next to PERILS INSURED. List the premise being covered, either in the Location Description or in the Remarks section. Enter the certificate holder information, and then check the box that applies to that certificate holder, such as Mortgagee, Lenders Loss Payable, or Loss Payee.",
    ["c0241"], CP, "workflow"))

# ---------------- c0242 ----------------
add(make(
    "Can I add an additional insured to a property policy for a certificate request?",
    "No. Additional Insured never applies to property; it only applies to liability. On a property evidence form the correct status for an interested party is Mortgagee, Lenders Loss Payable, or Loss Payee, checked in the certificate holder section.",
    ["c0242"], CP, "exclusion"))

add(make(
    "When would a lender insist on an ACORD 28 rather than a 27?",
    "When they require more detailed information about what is included on the policy. Some lenders or financial institutions specifically request or require evidence of property on an ACORD 28 for that reason. The ACORD 28 offers the most information regarding policy coverage of all the ACORD forms, but it goes deeper into specific coverages and how coverage applies, so it can be tricky to fill out and requires very specific detail. It is recommended that you review it with the producer or agency before issuing.",
    ["c0242"], CP, "compare"))

add(make(
    "Do the same pre-issuance checks apply to the ACORD 28?",
    "Yes. The same steps apply as for issuing the ACORD 27: first confirm that the lender or financial institution is specifically listed on the policy. If they are not, you must stop and confirm with the agency or producer whether the policy should be endorsed before issuing the evidence of property insurance.",
    ["c0242"], CP, "workflow"))

# ---------------- c0243 ----------------
add(make(
    "What is a surety bond?",
    "A surety bond is a type of insurance that is purchased or required in order to provide protection to a party against a loss if the bonded individual or entity fails to fulfill their contractual obligations. Put plainly, for a business owner it is a way to give customers peace of mind that promises will be delivered on, and a guarantee that they will not lose their money.",
    ["c0243"], SB, "definition"))

# ---------------- c0244 ----------------
add(make(
    "Who are the three parties to a surety bond?",
    "Three parties are involved and required for a surety bond to be executed. The Principal is the business owner, who makes the promises to do the job right and follow the rules. The Obligee is the party who wants those promises kept, such as the customer, city, village, or town. The Surety is the insurance carrier, which steps in and pays the Obligee on the Principal's behalf if the Principal cannot keep their promises.",
    ["c0244"], SB, "definition"))

add(make(
    "Why do contractors need surety bonds?",
    "In construction, surety bonds are commonly used to ensure that contractors and subcontractors fulfill their contractual obligations. They protect project owners or developers against financial loss if the contractor fails to complete the project or neglects to pay their suppliers or subcontractors, providing reassurance that the project will be completed as agreed. Surety bonds also matter in the financial sector, where banks and financial institutions may be required to obtain them to demonstrate adherence to regulations such as those on mortgage lending or consumer protection.",
    ["c0244"], SB, "scenario"))

# ---------------- c0245 ----------------
add(make(
    "Is a surety bond written on an occurrence or claims-made basis?",
    "Neither. Occurrence and claims-made are insurance-specific concepts and are not applicable to surety bonds. A surety bond is not an insurance policy but a financial guarantee provided by a surety company that the principal will fulfill their obligations, and it does not cover occurrences or claims the way an insurance policy does.",
    ["c0245"], SB, "compare"))

add(make(
    "How long does a surety bond stay in force?",
    "Surety bonds have their own terms and conditions, including a specified start date and end date, and they remain in force until the bond is cancelled or reaches its expiration date. They are continuous in nature, and the surety's liability is generally limited to the bond amount specified in the bond agreement.",
    ["c0245"], SB, "definition"))

add(make(
    "How is a bond document structured compared with a policy?",
    "Bond documents are generally much shorter than insurance policies; a typical bond may run only a few pages containing the essential terms, conditions, and obligations of the parties. The Bond Number is the equivalent of a policy number. There is only a single limit, which applies to all coverage provided by the bond, and signatures must be applied for the bond to be valid, with the required signatures varying by bond type.",
    ["c0245"], SB, "form"))

# ---------------- c0246 ----------------
add(make(
    "Which surety bond types come up most often for commercial clients?",
    "The most common bonds seen when servicing commercial clients are Notary Public Bonds, Fidelity Bonds, License and Permit Bonds, Contract Bonds, and Public Adjuster Bonds. For each, the things to learn are the purpose of the bond, how limits are determined, the underwriting guidelines, and the bond issuance and renewal processes.",
    ["c0245", "c0246"], SB, "definition"))

add(make(
    "What does a notary public bond protect against?",
    "A notary bond is required for individuals who wish to become notaries, to ensure they perform their duties ethically. It provides financial protection to the public against potential errors or misconduct committed by the notary during the notarization process, so if a notary makes a mistake or fails to fulfill their obligations and causes financial harm to an affected party, a claim can be made on the bond. The limit is typically small and is determined by the state or jurisdiction in which the notary operates, varying with the regulations in place.",
    ["c0246"], SB, "definition"))

add(make(
    "What does a notary public actually do?",
    "Notaries public act as impartial witnesses in the execution of various legal documents. Their main function is to verify the identity of the individuals signing the documents and to ensure the signatories understand the contents and implications of what they are signing. After verification the notary notarizes the document by signing their name and applying a special seal or stamp, which makes the document legal and enforceable.",
    ["c0246"], SB, "definition"))

# ---------------- c0247 ----------------
add(make(
    "A notary skipped verifying ID and the deed turned out to be fraudulent. What happens on the bond?",
    "The notary bond responds. In the training example, John notarized a property deed without verifying the identity of the signers as required by law, the signers were not the actual property owners, and the deed was fraudulent. When the true owners discovered the loss they filed a claim against John's notary bond, the surety company investigated and confirmed John had failed to follow proper notarization procedures, and the surety covered the financial losses the property owners incurred, up to the bond's limit.",
    ["c0247"], SB, "scenario"))

add(make(
    "What does an underwriter need to issue a new notary public bond?",
    "The underwriting requirements are the name and address of the individual to be named Notary Public, the limit of the bond, which is determined by the state, the effective date for coverage, and an original signature. Premiums are due upon issuance of the bond and can be paid online or mailed to the carrier.",
    ["c0247"], SB, "workflow"))

add(make(
    "How does a notary bond actually get issued and renewed?",
    "Issuance is very easy. You log onto any carrier website that issues them, enter the required information online, and the bond document is issued almost immediately and is available for electronic download; the notary stamp or seal is then mailed by the carrier to the individual once the premium has been received. For renewals, these bonds are continuous until cancelled, renewal certificates are issued automatically each year by the carrier, and the bond stays in force as long as the renewal premium is received.",
    ["c0247"], SB, "workflow"))

# ---------------- c0248 ----------------
add(make(
    "What is a fidelity bond?",
    "Fidelity bonds, also referred to as crime bonds, are designed to protect businesses and organizations against losses caused by employee dishonesty, theft, fraud, or other deceptive acts. They provide coverage when employees engage in fraudulent activities that cause financial harm to the employer. The limit is determined based on the value of the assets being insured, such as monies and securities that would be at risk for employees to steal.",
    ["c0248"], SB, "definition"))

add(make(
    "Fidelity bond or crime policy, which one does my client need?",
    "The key difference is scope. A Fidelity bond specifically addresses losses related to employee dishonesty, while a Crime policy provides broader coverage for various criminal acts such as robbery, burglary, and computer fraud. A business might choose a Fidelity bond over a Crime policy if it primarily seeks coverage for employee-related risks, and fidelity bonds are often more cost-effective for smaller businesses that need targeted protection for employee dishonesty without the broader coverage of a Crime policy.",
    ["c0248"], SB, "compare"))

# ---------------- c0249 ----------------
add(make(
    "We found out an employee has been embezzling. How does the fidelity bond claim go?",
    "The business files a claim on the fidelity bond with the surety company that issued it and provides evidence of the dishonest actions, including financial records and other relevant information. The surety company then conducts an investigation to verify the validity of the claim, and once it confirms the claim and the fraudulent activity, it compensates the business for the financial losses incurred, up to the bond's limit.",
    ["c0249"], SB, "scenario"))

add(make(
    "What underwriting information is needed for a fidelity bond?",
    "Fidelity bonds may have similar underwriting guidelines to a crime policy, and the requirements become more detailed as the size of the bond required increases. Underwriters will want the name and address of the business, the number of employees, the limit of the bond, which varies depending on how much money the company is looking to protect, the effective date for coverage, financials, and the risk management controls in place for employees with access to financial information. Premium varies with the bond limit needed and the risk management controls in place.",
    ["c0249"], SB, "workflow"))

add(make(
    "How are fidelity bonds issued and renewed?",
    "Issuance is either done automatically online through a carrier website, or it is available after underwriter review and approval, depending on the risk. Renewals work the same way as for notary bonds: the bonds are continuous until cancelled, renewal certificates are issued automatically each year by the carrier, and the bond remains in force as long as the renewal premium is received.",
    ["c0249"], SB, "workflow"))

add(make(
    "What are license and permit bonds for?",
    "License and permit bonds are essential for contractors or construction projects, and they are a standard requirement on that work. They apply whether the job is constructing a new building, renovating existing structures, or handling specialized projects.",
    ["c0249"], SB, "definition"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

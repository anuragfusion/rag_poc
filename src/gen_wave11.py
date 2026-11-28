import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make

WAVE = "11"
R = []
add = R.append

SB = "Surety Bonds"
UE = "Umbrella & Excess"

# ---------------------------------------------------------------- c0250
add(make(
    "Who are the three parties on a license and permit bond for a contractor?",
    "The Principal is the contractor, the Obligee is the city, town or village "
    "requiring the bond, and the Surety is the insurance company issuing the "
    "bond. License and permit bonds are a standard requirement set by local "
    "government or state authorities to ensure compliance with construction "
    "regulations, and they guarantee that the contractor will complete the "
    "project according to the agreed terms while providing financial "
    "protection to clients and project owners.",
    ["c0250"], SB, "definition"))

add(make(
    "How is the limit on a license and permit bond decided?",
    "The Obligee sets the bond amount, and it is determined based on the scale "
    "and complexity of the undertaking. It is typically set as a percentage of "
    "the total project cost, so the higher the project cost, the higher the "
    "bond amount will be. Because the Obligee dictates the limit, the agent "
    "does not select it the way a policy limit would be selected.",
    ["c0250"], SB, "numeric"))

add(make(
    "A contractor didn't finish the job to city code and the customer wants their money back. Which bond pays?",
    "The license and permit bond responds. The contractor was required to "
    "obtain the bond to ensure compliance with all the rules and regulations "
    "of the city where the work was performed, and when the contractor fails "
    "to complete the project according to city regulations the client files a "
    "claim against that bond to recover the damages needed to have the work "
    "re-done correctly.",
    ["c0250"], SB, "scenario"))

add(make(
    "What information does an underwriter need to issue a new license and permit bond?",
    "The underwriter requires the name of the Principal (the client), the name "
    "of the Obligee (the town, city or party requiring the bond), the type of "
    "bond, the limit of the bond as determined by the Obligee, the effective "
    "date for coverage, and the original Principal signature. Premium is due "
    "upon issuance and can be paid online or sent in by mail to the carrier "
    "within 20 days.",
    ["c0250"], SB, "form"))

# ---------------------------------------------------------------- c0251
add(make(
    "How are license and permit bonds issued and renewed?",
    "Issuance is done by logging into the carrier website and entering the "
    "required information online; the bond document is issued almost "
    "immediately and is available for electronic download and can be sent "
    "electronically to the client. License and permit bonds are continuous "
    "until cancelled, so renewal certificates are issued automatically each "
    "year by the carrier and the bond remains in force as long as the renewal "
    "premium is received.",
    ["c0251"], SB, "workflow"))

add(make(
    "What is a contract bond?",
    "Contract bonds encompass various surety bonds used to guarantee the "
    "fulfillment of contractual obligations. They ensure the project owner, "
    "who is the Obligee, is protected in case the contractor, who is the "
    "Principal, fails to perform as agreed and that failure leads to financial "
    "losses or other damages. The three common types are bid bonds, "
    "performance bonds and payment bonds.",
    ["c0251"], SB, "definition"))

add(make(
    "What percentage of the bid is a bid bond usually written for?",
    "A bid bond limit is determined as a percentage of the bid amount for the "
    "total contract value, typically between 5% and 10%. The bid bond ensures "
    "that a contractor who is awarded a project based on their bid will enter "
    "into the contract and provide the required performance bond if selected.",
    ["c0251"], SB, "numeric"))

# ---------------------------------------------------------------- c0252
add(make(
    "What is the difference between a performance bond and a payment bond?",
    "A performance bond guarantees that the contractor will complete the "
    "project according to the contract's terms and meet all performance "
    "requirements, while a payment bond ensures that the contractor will pay "
    "all subcontractors, suppliers and laborers involved in the project, "
    "protecting them from non-payment issues. The limit on each is usually "
    "100% of the total contract value.",
    ["c0251", "c0252"], SB, "compare"))

add(make(
    "What documents go into a contract bond submission?",
    "The underwriting information is specific to the bond being issued, so "
    "some are simple and need only a few pieces of information while others "
    "are more complex. Typically you need a bond application giving basic "
    "information about the principal, the obligee and the terms of the bond; "
    "the bond limit, which is a primary rating factor determining premium; "
    "financial statements where the Principal's financial stability must be "
    "assessed; project information such as the contract amount, duration and "
    "scope of work; the bond effective date; the bond form; and an indemnity "
    "agreement.",
    ["c0252"], SB, "form"))

add(make(
    "Do bond forms differ from state to state?",
    "Yes, bond forms will always vary by state. It is common for the form "
    "itself to be different even though the bond terms and conditions are "
    "generally the same. The carrier will have all bond forms on file, unless "
    "there is a state that has its own form, in which case the client sends it "
    "to you for the carrier to utilize and complete.",
    ["c0252"], SB, "form"))

add(make(
    "When does a surety ask for financial statements on a contract bond?",
    "Financial statements may be required to assess the Principal's financial "
    "stability and ability to meet the bond obligations, and this normally "
    "applies to large bond limit amounts. The bond effective date on a "
    "contract bond is usually the start of the project through the end of the "
    "project.",
    ["c0252"], SB, "workflow"))

# ---------------------------------------------------------------- c0253
add(make(
    "What is an indemnity agreement on a surety bond?",
    "An indemnity agreement is a contract between the surety company (the "
    "carrier) and the Principal (the contractor) in which the Principal agrees "
    "to indemnify and reimburse the surety for any losses or expenses it may "
    "incur as a result of providing the bond. It is common for large contract "
    "bonds, specifically performance bonds. Depending on the financial "
    "stability of the Principal, the carrier may require both the business and "
    "the individual owner to personally agree to indemnify the carrier in the "
    "event of a loss.",
    ["c0253"], SB, "definition"))

add(make(
    "How do I actually submit a contract bond to a carrier?",
    "Because contract bonds require underwriter review and approval, you need "
    "to contact the carrier you are submitting to for their particular "
    "submission and issuance process. Given the number of documents needed it "
    "is likely you will email the submission to the bond underwriter, although "
    "some carriers allow initial rating online to begin the submission "
    "process, after which an underwriter emails the agency directly for "
    "further documentation such as financials or indemnity agreements.",
    ["c0253"], SB, "workflow"))

add(make(
    "The job is running past the completion date on the bond. What do we do?",
    "Because the bond is for a specific contract, it carries an expiration "
    "date that matches the expected completion date of the project. If the "
    "project extends past that date, a Rider, which is an endorsement, can be "
    "issued to extend the bond, pending underwriter approval.",
    ["c0253"], SB, "endorsement"))

# ---------------------------------------------------------------- c0254
add(make(
    "A contractor was bonded for a $1.2 million office build and finished late. How does the performance bond claim play out?",
    "The contractor was required to obtain a performance bond for the full "
    "project amount to ensure the project was completed on time and within "
    "budget. Because the contractor failed to complete the project on time and "
    "the client suffered financial losses, the client files a claim against "
    "the performance bond. The Surety pays for the losses to XYZ Company, LLC, "
    "and if an indemnity agreement is in place the carrier will then seek "
    "reimbursement from the contractor for the losses paid.",
    ["c0253", "c0254"], SB, "scenario"))

add(make(
    "What is a utility bond?",
    "A utility bond is a type of surety bond in which the principal, a "
    "business or individual, guarantees payment for utility services they "
    "consume or use to the utility company. These bonds are often required by "
    "utility providers such as water, electricity or natural gas companies to "
    "ensure they receive payment for the services provided.",
    ["c0254"], SB, "definition"))

add(make(
    "Why would a utility company make my client post a bond?",
    "Utility bonds are typically required when a business or individual seeks "
    "to establish a new utility service account, or when there is a history of "
    "late or non-payment for utility services. Requiring the bond helps "
    "mitigate the risk to the utility company by providing financial security "
    "in case the principal defaults on payment.",
    ["c0254"], SB, "scenario"))

add(make(
    "Who sets the limit on a utility bond?",
    "The utility company sets the bond limit, generally based on the expected "
    "or historical utility usage and the potential risk of non-payment. The "
    "bond amount is often calculated as a percentage of the estimated utility "
    "costs for a certain period, and it may vary depending on the utility "
    "provider's policies.",
    ["c0254"], SB, "numeric"))

add(make(
    "What does an underwriter need to issue a utility bond?",
    "The underwriter needs the name of the Principal (the client), the name of "
    "the Obligee (the utility company requiring the bond), the limit of the "
    "bond as determined by the utility company, the effective date for "
    "coverage, an indemnity agreement where one is required, and financial "
    "statements.",
    ["c0254"], SB, "form"))

# ---------------------------------------------------------------- c0255
add(make(
    "How are utility bonds issued and renewed?",
    "Issuance is by logging into the carrier website and entering the required "
    "information online, after which the bond document is issued almost "
    "immediately pending underwriter approval. Utility bonds renew each year "
    "but are continuous until cancelled, so renewal certificates are issued "
    "automatically by the carrier and the bond remains in force as long as the "
    "renewal premium is received.",
    ["c0255"], SB, "workflow"))

add(make(
    "What is a public adjuster, and what is a public adjuster bond for?",
    "A public adjuster is a licensed professional who represents the insured "
    "party, an individual or business, in filing and negotiating insurance "
    "claims with insurance companies. Public adjusters work on behalf of the "
    "insured and not the insurance company, and they are commonly hired when a "
    "carrier has denied a claim or the insured believes they are not receiving "
    "fair or adequate payment. A public adjuster bond is a surety bond that "
    "regulates and protects the interests of third parties who hire a public "
    "adjuster, guaranteeing that the adjuster will adhere to all applicable "
    "laws and regulations and act in good faith and in the best interest of "
    "their clients.",
    ["c0255"], SB, "definition"))

# ---------------------------------------------------------------- c0256
add(make(
    "Our public adjuster padded a storm claim. Does his bond respond?",
    "Yes. In the training example, Rabi is hired by the insured Bharat to "
    "handle a storm damage claim, but during the claims process he acts "
    "unethically and dishonestly by intentionally exaggerating the extent of "
    "the damages and including fraudulent expenses in order to receive a "
    "higher payment for Bharat and himself. When the insurance company "
    "investigates and identifies the fraudulent elements, it decides to file a "
    "claim against Rabi's public adjuster bond.",
    ["c0255", "c0256"], SB, "scenario"))

add(make(
    "What does the underwriter need to issue a public adjuster bond?",
    "The underwriter needs the name of the Principal (the client), the name of "
    "the Obligee, which is usually the state the public adjuster is doing "
    "business in, the limit of the bond as determined by the state and the "
    "type of claims the adjuster handles, the effective date for coverage, the "
    "EIN, and original signatures and seals. The bond can be issued for one or "
    "two years, and there is usually a discount in premium for the two-year "
    "option.",
    ["c0256"], SB, "form"))

add(make(
    "Why do we recommend buying the two-year public adjuster bond?",
    "Public adjuster bonds generally expire on December 31st of each year in "
    "most states, which means a bond issued mid-year will generally expire in "
    "less than twelve months unless the client purchases the two-year bond up "
    "front. Buying the two-year bond is recommended because a discount is "
    "provided on the premium.",
    ["c0256"], SB, "workflow"))

# ---------------------------------------------------------------- c0257
add(make(
    "What is a rider on a surety bond?",
    "A rider is the equivalent of an endorsement and is the form used when any "
    "change needs to be made to a bond after its issuance. Riders are issued "
    "to correct a bond limit or to fix errors such as spelling mistakes or "
    "other typos, and they are processed directly on the carrier website and "
    "are usually available immediately for print.",
    ["c0256", "c0257"], SB, "endorsement"))

add(make(
    "What makes a bond an \"Original\" bond?",
    "In general electronic copies of a bond are acceptable once issued, but "
    "some requirements that vary by state, city or village call for an "
    "original. For a bond to be considered Original, the bond document must be "
    "printed, it must be either stamped or have a seal attached, and it is "
    "then mailed or given to the Principal for their wet signature. Depending "
    "on the bond, original signatures by the Principal along with a stamp or "
    "seal may be required, and each state and bond form has its own "
    "requirements.",
    ["c0257"], SB, "workflow"))

add(make(
    "Should I send the client an electronic copy of the bond or wait for the original?",
    "You are always encouraged to send an electronic copy of the bond to the "
    "client first, unless they specifically advise up front that the bond must "
    "be considered an Original. Electronic copies are generally acceptable "
    "once the bond is issued, and only certain requirements that vary by "
    "state, city or village demand that an original be produced.",
    ["c0257"], SB, "workflow"))

# ---------------------------------------------------------------- c0258
add(make(
    "Our office doesn't have the carrier's bond seal. How do we get an original bond to the client?",
    "Carrier stamps or seals are normally provided to an agency when it is "
    "first appointed with the carrier to issue bonds, but if the agency does "
    "not have them available you can call the carrier's bond department line "
    "and ask that they print and mail an original bond directly to the client. "
    "You should also order the stamps or seals so they are on hand next time. "
    "The mailed original will take 2-3 days before reaching the client, and "
    "this is the only other alternative.",
    ["c0257", "c0258"], SB, "workflow"))

add(make(
    "What does it mean when a bond has to be notarized?",
    "It means the Principal's signature must be witnessed and signed by a "
    "notary public. The Principal takes the bond document to their local "
    "government office to be witnessed as they sign it; the notary public "
    "requires identification from the Principal to confirm who they are, "
    "witnesses the signing, and then provides their stamp and signature "
    "confirming verification of the document. Notary publics can usually be "
    "found at post offices, city or town department offices, or even "
    "libraries, and an agency with many clients needing original bonds usually "
    "keeps a notary public inside the office.",
    ["c0258"], SB, "workflow"))

add(make(
    "What is a continuation certificate on a surety bond?",
    "Most surety bonds automatically renew each year because coverage is "
    "considered continuous until cancelled, and rather than re-issuing the "
    "full bond form each year the way a traditional policy is re-issued, the "
    "carrier issues a continuation certificate. It is a one page document "
    "downloaded from the carrier website each year that shows evidence of the "
    "renewal to the original bond. The continuation certificate is then placed "
    "on top of the original bond document, combined into a single document, "
    "and sent to the client.",
    ["c0258"], SB, "definition"))

# ---------------------------------------------------------------- c0259
add(make(
    "Can I quote a surety bond under our existing commercial appointment with the carrier?",
    "No. Many standard carriers such as Hartford, Travelers and C.N.A. have a "
    "surety department that issues bonds, but carrier appointments for surety "
    "bonds are separate from general commercial property and casualty "
    "appointments. There will be a separate agency number, carrier portal and "
    "log-in credentials required, so check with your agency for the list of "
    "carriers they are currently appointed with for surety bonds before you "
    "begin quoting.",
    ["c0258", "c0259"], SB, "workflow"))

add(make(
    "Which carriers are most used for surety bonds?",
    "Hartford and C.N.A., which writes surety business as Western Surety, are "
    "generally the top two most utilized carriers for surety bonds. Travelers "
    "is also named as a standard carrier with a surety department that issues "
    "bonds.",
    ["c0259"], SB, "definition"))

# ---------------------------------------------------------------- c0260
add(make(
    "Why would a business need umbrella liability coverage?",
    "Because accidents can happen at any time and lawsuits can be costly, and "
    "without proper protection a single severe lawsuit can put a business in "
    "financial jeopardy, possibly even leading to bankruptcy. When a business "
    "faces an unexpected catastrophic claim, or multiple large claims in one "
    "year, umbrella liability provides an extra layer of protection on top of "
    "the primary liability program.",
    ["c0260"], UE, "definition"))

add(make(
    "Which policies count as primary liability insurance?",
    "Liability insurance protects individuals and businesses from financial "
    "losses resulting from their legal responsibility for injuries to others "
    "or damage to their property. The examples given are General Liability, "
    "Employee Benefits Liability, Auto Liability, Employer's Liability under "
    "Workers Compensation, Professional Liability, Products Liability, Liquor "
    "Liability and Employment Practices Liability.",
    ["c0260"], UE, "definition"))

# ---------------------------------------------------------------- c0261
add(make(
    "In what order do the primary policy and the umbrella pay a liability claim?",
    "The primary liability policy is the first to respond, covering the costs "
    "of legal defense, settlements or judgments up to its policy limit. "
    "Depending on the severity of the claim that limit may not be enough to "
    "cover all the expenses, and once the limits of the primary liability "
    "policy are exhausted the umbrella coverage activates and extends "
    "additional financial protection. The umbrella sits on top of the primary "
    "policies, offering a higher coverage limit to handle the remaining costs.",
    ["c0261"], UE, "workflow"))

add(make(
    "A toy maker was hit with a $3,000,000 products verdict but only carries $2,000,000. What does the umbrella do?",
    "The primary general liability policy pays up to its $2,000,000 "
    "Products/Completed Operations limit, and without umbrella coverage ABC "
    "Manufacturing would have to pay the excess $1,000,000 out of pocket, "
    "potentially crippling their financial stability. Because ABC "
    "Manufacturing did purchase an Umbrella Liability policy with limits of "
    "$5,000,000, the umbrella picks up the additional $1,000,000 the company "
    "would otherwise have had to pay itself.",
    ["c0261"], UE, "scenario"))

# ---------------------------------------------------------------- c0262
add(make(
    "What is umbrella liability coverage?",
    "Umbrella liability coverage is an extra layer of protection that provides "
    "additional limits above and beyond the limits of the primary liability "
    "policies. Umbrella policies can also offer a broader scope of protection "
    "than the underlying coverage, which excess liability does not do.",
    ["c0262"], UE, "definition"))

add(make(
    "Can an umbrella policy cover something the general liability policy excludes?",
    "It may. Primary liability policies such as General Liability, Commercial "
    "Auto Liability or Professional Liability are designed to cover specific "
    "risks, and there may be scenarios where a claim falls outside their "
    "scope. For example, a General Liability policy might not cover certain "
    "personal and advertising injury claims like slander or libel, and in such "
    "cases the umbrella policy may be able to step in and fill the gaps. This "
    "is not always the case, but it is a possibility for an umbrella policy.",
    ["c0262"], UE, "exclusion"))

add(make(
    "Excess liability vs umbrella liability - what is the actual difference?",
    "Both provide additional limits on top of the primary liability policy "
    "limits, but excess liability insurance does not provide coverage for "
    "claims that are not covered by the primary policies; it simply extends "
    "the policy limits for specific underlying primary policies. An excess "
    "policy follows the exact terms, conditions and exclusions of the primary "
    "liability policy, which is referred to as follow-form, so where an "
    "umbrella might include wording for libel and slander that the primary "
    "excludes and fill that gap, the excess policy would not broaden the scope "
    "of coverage or include additional protections.",
    ["c0262", "c0263"], UE, "compare"))

# ---------------------------------------------------------------- c0263
add(make(
    "What does \"follow-form\" mean on an umbrella policy?",
    "Follow-form means the coverage provided mirrors the terms, conditions and "
    "exclusions of the underlying primary policy, so the umbrella or excess "
    "policy follows the form of the primary policy and coverage stays "
    "consistent. It generally only needs to be specified for an umbrella "
    "policy, since an excess policy is already designed to follow the exact "
    "coverage, terms and conditions of the primary liability policy.",
    ["c0263"], UE, "definition"))

add(make(
    "Why does a certificate holder ask that the umbrella be follow-form?",
    "Certificate holders request follow-form wording because it can simplify "
    "the claims process, since there would be no need to interpret conflicting "
    "policy language between the primary policy and the umbrella policy. If a "
    "claim is covered under the primary policy, it will be covered the same "
    "way under the umbrella policy as well. You will sometimes see this stated "
    "as a certificate of insurance requirement.",
    ["c0263"], UE, "form"))

add(make(
    "Are umbrella policies written on an occurrence or a claims-made basis?",
    "Unlike primary liability policies, which can be written either way, "
    "umbrella and excess policies are almost always offered as "
    "occurrence-based policies, meaning they cover occurrences that happen "
    "during the policy period regardless of when the claim is reported.",
    ["c0263"], UE, "compare"))

# ---------------------------------------------------------------- c0264
add(make(
    "Our GL is claims-made and the umbrella is follow-form. Does the umbrella still work like an occurrence policy?",
    "No. If the umbrella or excess policy is written on a follow-form basis it "
    "adopts the same coverage triggers and policy form as the underlying "
    "primary policies, so a claims-made General Liability policy makes the "
    "umbrella respond in the same manner and only according to how the GL "
    "policy responds. In the worst case, where a claim is made during the "
    "policy period but not reported until after policy expiration and the "
    "primary GL carrier denies it, the follow-form umbrella or excess policy "
    "would also deny coverage.",
    ["c0264"], UE, "scenario"))

add(make(
    "A slip and fall settles for $2 million with a $1 million GL limit and a $5 million umbrella. Who pays what?",
    "The primary General Liability policy covers the first $1 million of the "
    "claim, because that is the maximum per claim limit for that policy. Since "
    "the claim exceeds the primary limit, the umbrella coverage kicks in and "
    "covers the remaining $1 million of the $2 million settlement.",
    ["c0264"], UE, "scenario"))

# ---------------------------------------------------------------- c0265
add(make(
    "After the umbrella pays $1 million of a $5 million aggregate, how much is left for the rest of the year?",
    "The umbrella has $4,000,000 in policy limits remaining. The aggregate is "
    "eroded by what the policy pays, so once $1 million of the $5 million "
    "policy aggregate has been paid out, another claim during the same policy "
    "period under the General Liability or another underlying primary "
    "liability policy can still be covered as long as it does not exceed the "
    "remaining $4 million.",
    ["c0265"], UE, "numeric"))

add(make(
    "What is the difference between the per claim limit and the policy aggregate on an umbrella?",
    "The per claim limit determines the maximum amount the insurer will pay "
    "for a single claim, and it is separate from the limits of the primary "
    "liability policies; when a claim exceeds the primary limits the umbrella "
    "takes over up to that per claim amount. The policy aggregate is the "
    "maximum the policy will pay for all covered claims combined during the "
    "policy period, and once the aggregate limit is reached the policy will no "
    "longer provide coverage for any further claims.",
    ["c0265"], UE, "compare"))

add(make(
    "What limits do umbrella and excess policies typically come in?",
    "Typical policy limits range from $1,000,000 to $10,000,000, and higher "
    "limits are available for businesses with significant liability exposures "
    "if needed.",
    ["c0265"], UE, "numeric"))

# ---------------------------------------------------------------- c0266
add(make(
    "What does it mean that the underlying limits are \"increased\" by the umbrella on the Schedule of Insurance?",
    "When primary liability policies are listed under the Schedule of "
    "Insurance section of an umbrella or excess policy, their limits are "
    "essentially increased by the limit amount shown on the umbrella or excess "
    "declarations page. For a client with a $5,000,000 umbrella per claim "
    "limit and underlying General Liability of $1,000,000 per claim / "
    "$2,000,000 aggregate, Auto Liability of $1,000,000 Combined Single Limit "
    "and Employers Liability of $1,000,000 per claim, the actual available "
    "limits become $5,000,000 per claim / $7,000,000 aggregate for General "
    "Liability, $6,000,000 Combined Single Limit for Auto, and $6,000,000 per "
    "claim for Employers Liability.",
    ["c0265", "c0266"], UE, "numeric"))

add(make(
    "Client has a $2,000,000 umbrella over $1,000,000 GL, $1,000,000 auto and $500,000 Employers Liability. What are the total limits?",
    "With those scheduled under the umbrella, the available limits become "
    "General Liability of $3,000,000 per claim and $4,000,000 aggregate, Auto "
    "Liability of $3,000,000 Combined Single Limit, and Employers Liability of "
    "$2,500,000 per claim. Each underlying limit is increased by the "
    "$2,000,000 umbrella per claim limit. This concept matters when you check "
    "contract requirements for certificates of insurance.",
    ["c0266"], UE, "numeric"))

# ---------------------------------------------------------------- c0267
add(make(
    "Is an umbrella more likely to carry a deductible or an SIR?",
    "Both deductibles and self-insured retentions can apply to umbrella and "
    "excess liability policies, but SIRs are more common. An SIR functions "
    "similarly to a deductible in that the insured is responsible for paying a "
    "specified amount of each claim before the policy coverage is triggered, "
    "and the normal SIR or deductible amounts range from $0 to $10,000.",
    ["c0267"], UE, "compare"))

add(make(
    "How does a self-insured retention actually work when the attorney bills come in?",
    "A self-insured retention is like a front-end deductible, meaning the "
    "insured must handle paying all the claim costs to the specific parties as "
    "they are incurred, up to the SIR amount shown on the declarations page. "
    "So legal fees billed by attorneys are billed to the insured for immediate "
    "payment up to the SIR amount, rather than being submitted to the carrier "
    "for payment. With a true deductible, all costs are submitted to the "
    "carrier up front and billed back to the insured later up to the "
    "deductible shown on the policy. Once the SIR or deductible is satisfied, "
    "coverage kicks in for payment by the carrier.",
    ["c0267"], UE, "definition"))

add(make(
    "What does \"underlying\" mean in umbrella terminology?",
    "Primary liability policies such as General Liability, Commercial Auto "
    "Liability and Workers' Compensation are referred to as underlying "
    "policies, and they are the most common primary liability policies to be "
    "listed on an umbrella policy. The term indicates that these primary "
    "policies form the foundation of the insurance program, serving as the "
    "initial layer of protection against specific risks and liabilities. For "
    "coverage to be triggered under the umbrella or excess policy, the "
    "specific primary policies must be scheduled and explicitly listed on its "
    "declarations under the Schedule of Underlying Insurance section.",
    ["c0267"], UE, "definition"))

# ---------------------------------------------------------------- c0268
add(make(
    "What happens if a liability policy isn't listed on the umbrella's Schedule of Underlying Insurance?",
    "If a primary policy is not listed, or is excluded from the umbrella or "
    "excess policy, the additional coverage provided by the umbrella or excess "
    "policy will not apply to that specific underlying policy. Scheduling is "
    "what triggers coverage, so the policy has to be explicitly listed on the "
    "declarations.",
    ["c0268"], UE, "exclusion"))

add(make(
    "What details does the carrier need to add an underlying policy to the umbrella?",
    "To include an underlying policy on an umbrella or excess liability policy "
    "you need to provide the carrier with the primary policy carrier name, the "
    "policy number, the effective dates, and the coverage limits.",
    ["c0268"], UE, "workflow"))

add(make(
    "With GL, Auto and Employer's Liability scheduled and a $10,000 SIR, when does the umbrella money actually start?",
    "If any of those scheduled policies experience claims that exceed their "
    "per claim limits, the additional $2,000,000 umbrella limit kicks in to "
    "pay additional claim costs. That is only after the insured has satisfied "
    "the $10,000 self-insured retention shown on the declarations.",
    ["c0268"], UE, "scenario"))

# ---------------------------------------------------------------- c0269
add(make(
    "What drives the premium on an umbrella or excess policy?",
    "The primary rating factors are closely tied to the underlying policy "
    "coverage, premiums and exposures. Carriers evaluate the limits and types "
    "of underlying policies in place along with their corresponding premiums "
    "and exposures, and the umbrella premium is typically based on the total "
    "liability limit it provides and is correlated with the liability limits "
    "of the underlying policies. When the coverage, premiums or exposures of "
    "the underlying policies increase, that indicates higher potential "
    "liability risk, so the umbrella or excess premium increases as well.",
    ["c0268", "c0269"], UE, "workflow"))

add(make(
    "What does Part 2 of the umbrella course cover?",
    "Part 2 moves from coverage fundamentals to account management and special "
    "servicing requirements, covering underwriting requirements, application "
    "requirements, marketing submissions to carriers, the certificate of "
    "insurance, claim reporting and final audits.",
    ["c0269"], UE, "workflow"))

# ---------------------------------------------------------------- c0270
add(make(
    "What client information is typically required for an umbrella liability submission?",
    "Underwriters typically need the business details, meaning the legal name "
    "of the business, mailing address, physical location address if different, "
    "phone number, email address and the date the business was established. "
    "They also need the business type and the industry in which it operates, "
    "plus a copy of any underlying policy that will be added to the schedule "
    "of underlying insurance on the declarations page.",
    ["c0269", "c0270"], UE, "form"))

add(make(
    "I don't have copies of the underlying policies yet. What is the minimum I can submit?",
    "The underlying policy copies can normally be provided at binding, but at "
    "a minimum you need to provide the line of business to be scheduled plus "
    "its rating factors such as payroll, revenue and vehicle information, or "
    "you can submit the underlying ACORD applications instead. You also need "
    "the effective and expiration dates, the limits, and the expiring or "
    "current policy premiums for each line of business.",
    ["c0270"], UE, "workflow"))

add(make(
    "Which ACORD application is used for umbrella and excess?",
    "The proper umbrella or excess application is the ACORD 131. For an online "
    "submission you may not be required to complete any application, but you "
    "will be required to complete an ACORD application within the agency "
    "management system and may be required to send a signed ACORD to an "
    "underwriter as part of the submission process or in order to bind "
    "coverage. The application has different sections for underlying policy "
    "information, and if you are not looking to have a particular coverage "
    "scheduled you can simply skip that section or enter \"N\".",
    ["c0270"], UE, "form"))

# ---------------------------------------------------------------- c0271
add(make(
    "Should I schedule every liability policy the client has on the umbrella?",
    "No. While almost any liability policy can be added to the umbrella or "
    "excess policy, that does not mean every liability policy should be "
    "scheduled. The more coverages added, the higher the premium will be, "
    "because you are increasing the exposure to the umbrella carrier. Some "
    "insureds only want umbrella or excess coverage to fulfill contract "
    "requirements for certificate purposes and may only want to schedule the "
    "minimum liability policies required.",
    ["c0271"], UE, "workflow"))

add(make(
    "Which coverages get overlooked when scheduling underlying policies on an umbrella?",
    "Employee Benefits Liability is easily missed because it is included as "
    "part of the General Liability policy. Liquor Liability is another, since "
    "it can be a stand-alone policy or included with the General Liability "
    "policy, so for a restaurant, tavern or entertainment venue with alcohol "
    "you should double check whether it needs to be included. Products "
    "Liability is a third, because it can sometimes be written separately from "
    "the General Liability policy for high-risk insureds such as "
    "manufacturers. Good practice is to have a complete list of all liability "
    "policies and coverages and have the agency or insured verify which should "
    "be included.",
    ["c0271"], UE, "workflow"))

# ---------------------------------------------------------------- c0272
add(make(
    "Which carrier should I approach first for an umbrella quote?",
    "Always begin with the carrier writing the underlying liability policies "
    "that should be listed in the Underlying Schedule of Insurance. Most "
    "standard carriers will not write umbrella or excess coverage unless they "
    "write the underlying primary liability coverages as well, which is a very "
    "common underwriting guideline for most small business risks unless the "
    "industry is high-risk or specialized.",
    ["c0271", "c0272"], UE, "workflow"))

add(make(
    "The carrier writing the GL declined the umbrella. Where do I go next?",
    "If the carrier who writes the primary liability coverage declines, you "
    "will likely need to submit to a wholesale broker to access other "
    "non-standard markets, which can provide a stand-alone quote for umbrella "
    "or excess coverage without the requirement of writing the underlying "
    "liability policies.",
    ["c0272"], UE, "workflow"))

add(make(
    "Two umbrella quotes came back with very different premiums. What do I check?",
    "Check the coverage limits so all quotes offer the same coverages and "
    "limits, and note any differences. Check the deductibles or SIR, noting "
    "which are SIR options versus true deductibles, since a deductible option "
    "is generally preferred over an SIR. Check retroactive dates where prior "
    "claims-made coverage was in place so the quotes pick up the same "
    "retroactive date as the expiring policy and avoid gaps, and where "
    "retroactive dates do not apply see whether the quote has prior acts "
    "wording. Also check whether the policy form is occurrence or claims-made "
    "and that the underlying insurance policies are the same on all quotes. If "
    "you find differences, go back to the underwriter and ask for revisions so "
    "the terms compare properly.",
    ["c0272"], UE, "compare"))

# ---------------------------------------------------------------- c0273
add(make(
    "Why would a monoline umbrella quote price differently from one with the same carrier as the GL?",
    "Because umbrella and excess premiums depend on the underlying policy "
    "premiums and rating factors, you have to make sure all carriers are "
    "rating with the same information. If you are quoting the underlying GL, "
    "Auto and Workers Compensation with the same carrier as the umbrella, that "
    "carrier may be using the quoted premiums and rating exposures it used for "
    "the underlying coverages, whereas a monoline umbrella quoted with a "
    "completely different carrier may have been given expiring premiums and "
    "exposures. That difference shows up in the quoted premium and is always "
    "worth checking when comparing carrier quotes.",
    ["c0273"], UE, "compare"))

add(make(
    "Which form is umbrella liability evidenced on, and what should I check before issuing the certificate?",
    "Umbrella Liability is always evidenced and issued on the ACORD 25 form, "
    "and if the ACORD application is completed properly within the agency "
    "management system the policy information and limits should automatically "
    "populate on the certificate. Before issuing, be mindful that the correct "
    "Umbrella or Excess box is checked, that the Claims-Made or Occurrence box "
    "is checked, and that the Deductible or Self-Insured box is checked with "
    "the appropriate amount filled in.",
    ["c0273"], UE, "form"))

add(make(
    "Do we show the umbrella on every certificate of insurance?",
    "Yes, umbrella or excess coverage should always be shown on a certificate "
    "of insurance, unless the insured or the agency tells you otherwise.",
    ["c0273"], UE, "workflow"))

# ---------------------------------------------------------------- c0274
add(make(
    "A contract asks for higher limits than the client's primary policies carry. How do I check whether they already have enough?",
    "Step one is to check whether an existing umbrella or excess policy is in "
    "place; if not, you will likely need to quote a new umbrella with enough "
    "limits to satisfy the contract. Step two is to confirm the underlying "
    "liability policies scheduled under that umbrella, because if a primary "
    "policy that falls short of the contract limit is not listed in the "
    "Schedule of Underlying Insurance you may need to request an endorsement "
    "to add it. Step three is to confirm the umbrella limit: if the umbrella "
    "limit plus the primary liability policy limit meets the contract required "
    "limits you are ok to proceed, and if the two combined are still lower "
    "than the requirement you will likely need to quote an endorsement to "
    "increase the umbrella policy limit.",
    ["c0273", "c0274"], UE, "workflow"))

add(make(
    "A certificate request asks for $2,000,000 GL, auto and Employer's Liability. The client has $1,000,000 on each plus a $1,000,000 umbrella. Is that enough?",
    "Yes, assuming all three primary policies are scheduled on the umbrella, "
    "which they are in this example. The client carries General Liability of "
    "$1,000,000 per occurrence with a $2,000,000 aggregate, Commercial Auto of "
    "$1,000,000 Combined Single Limit and Employer's Liability of $1,000,000 "
    "per claim, all listed in the Underlying Schedule of Insurance, plus a "
    "$1,000,000 umbrella per claim limit and aggregate. Adding the umbrella "
    "limit to each scheduled primary limit brings each line to $2,000,000, "
    "which meets the contract requirement.",
    ["c0274"], UE, "scenario"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

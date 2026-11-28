import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make

WAVE = "05"
R = []
add = R.append

EPLI = "EPLI"
GL = "General Liability"

# ---------------------------------------------------------------- c0100 EPLI
add(make(
    "What form is proof of insurance for EPLI issued on?",
    "Proof of insurance for Employment Practices Liability (EPLI) is always issued "
    "on the Acord 25 certificate of liability form. Because EPLI is not one of the "
    "pre-printed coverage lines, you will likely need to manually enter it into the "
    "blank space left for specialty coverages at the bottom of the certificate.",
    ["c0100"], EPLI, "form"))

add(make(
    "Walk me through completing an Acord 25 for an EPLI policy.",
    "Start with the producer/agent information and the named insured, then enter the "
    "location address, which is not the mailing address and should evidence the location "
    "to which coverage applies. Enter the insurer information making sure it is the "
    "underwriting company and not the parent name of the carrier, with the NAIC number "
    "that matches that underwriting company, and manually type the insurer letter "
    "(A, B, C, D, E or F) matching that underwriting company in the upper right-hand "
    "corner. Then manually type the line of business \"Employment Practices Liability\" "
    "into the blank field below the other coverages listed, along with the policy number, "
    "effective and expiration dates, and the per claim and aggregate limits for all "
    "coverages. Finish with the certificate holder name and address and the electronic "
    "signature of a licensed producer.",
    ["c0100"], EPLI, "workflow"))

add(make(
    "On an EPLI certificate, should I put the parent carrier name in the insurer field?",
    "No. The insurer information must be the underwriting company, not the parent name "
    "of the carrier. The NAIC number you enter has to match that same underwriting "
    "company, and the insurer letter you manually type in the upper right-hand corner "
    "must also match the carrier underwriting company.",
    ["c0100"], EPLI, "form"))

# ---------------------------------------------------------------- c0101 EPLI
add(make(
    "What is an endorsement?",
    "An endorsement is a written document issued by the insurance carrier that modifies "
    "or adds specific terms, coverages, or conditions to the original policy. On an "
    "Employment Practices Liability policy it is rare that a mid-term endorsement will "
    "be issued.",
    ["c0101"], EPLI, "definition"))

add(make(
    "How do I process an EPLI endorsement request from a client?",
    "Begin by receiving the request from the client for the changes they want, then email "
    "the endorsement request to the underwriter including the effective date of the change "
    "and a specific description of the changes needed. Follow up with the carrier on the "
    "status of the endorsement if it is not received within 30 days or if it is unavailable "
    "on the carrier portal. When it arrives, check the endorsement for accuracy and update "
    "the agency management system with the changes, including any necessary billing. "
    "Finally, send the endorsement to the client with an explanation of what has changed, "
    "including premium changes and the agency invoice if applicable.",
    ["c0101"], EPLI, "workflow"))

add(make(
    "How far out should the EPLI renewal process be started?",
    "The policy renewal process for Employment Practices Liability policies should be "
    "started within 60 to 90 days of policy expiration. The first step is to obtain and "
    "evaluate 5 years of loss history if available or applicable, and if there are any "
    "open claims, reach out to the adjuster for status so that information can be included "
    "for underwriters during the marketing process.",
    ["c0101"], EPLI, "numeric"))

add(make(
    "What goes into an EPLI renewal submission?",
    "The renewal submission includes the required Acord and supplemental applications "
    "prepared with updated exposure information, along with loss runs. Before preparing "
    "those, you review and obtain updates from the client on all primary rating exposures "
    "such as the number of employees for the upcoming year. The submission goes to the "
    "underwriter to begin negotiating renewal terms, which also helps determine whether "
    "further marketing efforts are required.",
    ["c0101"], EPLI, "workflow"))

# ---------------------------------------------------------------- c0102 EPLI
add(make(
    "What usually triggers an EPLI claim?",
    "A common trigger for an Employment Practices Liability claim is the filing of a "
    "charge with the Equal Employment Opportunity Commission (EEOC). The filing of an "
    "EEOC charge is often the first formal step in the claims process, and the client "
    "will generally forward copies of the charge to the agent for reporting to the carrier.",
    ["c0102"], EPLI, "scenario"))

add(make(
    "What is the EEOC and what does it do with a charge?",
    "The EEOC is the Equal Employment Opportunity Commission, a federal agency responsible "
    "for enforcing federal laws that make it illegal to discriminate against a job applicant "
    "or an employee. When an individual believes they have been discriminated against, they "
    "can file a charge with the EEOC, which will then investigate the charge and may take "
    "further action, such as filing a lawsuit against the employer.",
    ["c0102"], EPLI, "definition"))

add(make(
    "An employee filed an EEOC charge against my client. Which policy year does the EPLI claim go under?",
    "Unless the policy is written on an occurrence form, the claim will generally be filed "
    "during the policy year in which the EEOC charge was first made. The client will normally "
    "forward copies of the EEOC charge to you as the agent so you can report it to the carrier.",
    ["c0102"], EPLI, "scenario"))

# ---------------------------------------------------------------- c0103 GL
add(make(
    "What is a submission in General Liability?",
    "A submission refers to the process of presenting an application or proposal for "
    "insurance coverage to an insurance underwriter or carrier. It acts as a representation "
    "of the client's profile and desired coverage, and it is what allows you to obtain "
    "accurate quotes. You must create one before you can begin the marketing process, "
    "whether the account is new business or a renewal.",
    ["c0103"], GL, "definition"))

add(make(
    "What are the three parts of creating a complete GL submission?",
    "A full and complete General Liability submission has three parts: complete client "
    "underwriting information, complete applications, and 3 to 5 years of claim history "
    "or loss runs. Gathering full and complete underwriting information is essential to "
    "determine appropriate coverage to quote, properly rate the risk, and answer "
    "underwriting questions for best pricing, and it also increases your chances of "
    "better pricing with the carrier or underwriter.",
    ["c0103"], GL, "workflow"))

add(make(
    "What business details do I need from a client before quoting GL?",
    "You need the legal name of the business, mailing address, physical location address "
    "if different, phone number, email address, and the date the business was established. "
    "Alongside those business details you also collect ownership information, specifically "
    "the owner's full name and number of years of experience.",
    ["c0103"], GL, "workflow"))

# ---------------------------------------------------------------- c0104 GL
add(make(
    "What operational and exposure information do I need to quote a GL policy?",
    "You need the nature of the business operations and a detailed description of the "
    "services provided or the types of products manufactured or sold, the total square "
    "footage of the physical location to be covered, and the total estimated annual "
    "revenue. If the risk is a contractor, you also need the total estimated annual payroll.",
    ["c0104"], GL, "workflow"))

add(make(
    "My client uses 1099 subcontractors. What do I need to ask?",
    "Confirm whether 1099 contracted labor is utilized, and if yes, find out what percentage "
    "of the work is subcontracted and what the total estimated subcontracted payroll is for "
    "the upcoming year. This is part of the standard client underwriting information "
    "requirements for a General Liability submission.",
    ["c0104"], GL, "scenario"))

add(make(
    "Why do I ask whether the business offers health or 401k benefits when quoting GL?",
    "You confirm whether the business provides health or 401k benefits for employees in "
    "order to determine the need for Employee Benefits coverage. It is one of the standard "
    "client underwriting information items collected alongside confirming whether special "
    "endorsements such as Additional Insured, Waiver of Subrogation, or Primary "
    "Non-Contributory are required.",
    ["c0104"], GL, "scenario"))

add(make(
    "What should I look for in the client's existing GL policy?",
    "Obtain a copy of the existing policy and review it for existing coverage limits, "
    "deductibles, policy form type such as occurrence or claims-made, special endorsements, "
    "and any other coverage types to be included. You should also clarify the coverage "
    "limits the client wants or that may be required to satisfy contract purposes.",
    ["c0104"], GL, "workflow"))

# ---------------------------------------------------------------- c0105 GL
add(make(
    "Which Acord forms do I use for a General Liability application?",
    "The Acord 125 is the standard application form used when preparing a submission and "
    "carries all of the basic information for the client. The Acord 126 is the application "
    "used specifically for General Liability. Both can be generated by almost any agency "
    "management system once the general client information has been entered.",
    ["c0105"], GL, "form"))

add(make(
    "If the carrier lets me rate online without an application, why bother completing the Acord forms?",
    "Most carrier online rating platforms do allow initial quoting without an application, "
    "but completing the Acord applications in your agency management system ahead of quoting "
    "online is beneficial for three reasons. It ensures the accuracy of the information "
    "provided during the quoting process and assists in answering underwriting questions, "
    "it serves as a valuable reference for the agency if any errors are discovered later, "
    "reducing the risk of inconsistencies and improving efficiency, and it helps maintain "
    "accurate and organized records within the agency management system for future reference.",
    ["c0105"], GL, "workflow"))

# ---------------------------------------------------------------- c0106 GL
add(make(
    "What is a loss run?",
    "Loss runs are reports that provide a detailed history of the claims filed by a "
    "business, including information such as claim dates, descriptions, and associated "
    "costs. They give the carrier a high-level idea of how safely a business runs their "
    "operations and help determine whether the business is a good risk.",
    ["c0106"], GL, "definition"))

add(make(
    "How many years of loss runs do carriers want for GL?",
    "As a standard, carriers prefer to review 3 to 5 years of loss runs, if applicable, in "
    "order to properly underwrite and rate the policy premium. The number of years can vary "
    "to more or less depending on the size and complexity of the account.",
    ["c0106"], GL, "numeric"))

add(make(
    "Can I get a GL quote without loss runs?",
    "Most carrier online rating systems will allow you to request a quote online without "
    "loss runs, but they will often require copies in order to bind coverage. There are "
    "also instances where loss runs may not apply at all, such as when they are unavailable "
    "because the company did not need or have prior coverage, or when the company is newly "
    "formed with no prior history.",
    ["c0106"], GL, "scenario"))

add(make(
    "Why does claims history matter so much in submission preparation?",
    "Claims history plays a vital role because it provides valuable insights into the past "
    "claims experience of a business, allowing underwriters to assess the risk profile and "
    "determine appropriate coverage and pricing. The key aspects to understand are "
    "requesting loss runs, evaluating a loss run, and the impact of open versus closed claims.",
    ["c0106"], GL, "definition"))

# ---------------------------------------------------------------- c0107 GL
add(make(
    "What is an Agent of Record?",
    "The Agent of Record is the current authorized insurance agent or broker who is "
    "officially designated as the representative for an insurance policyholder. Whether you "
    "or your agency hold that designation determines how you go about obtaining loss runs.",
    ["c0107"], GL, "definition"))

add(make(
    "How do I get loss runs on a renewal versus new business?",
    "For renewals you can simply request copies of loss runs either from the online carrier "
    "website through the agent portal or by sending an email request directly to an "
    "underwriter. For new business you would need to ask the client to obtain copies of "
    "their loss history from their current agent, and by law that other agent must provide "
    "copies to the client within 30 days of the request.",
    ["c0107"], GL, "compare"))

add(make(
    "The prospect's current agent won't respond with loss runs. What are my options?",
    "There are two alternatives. A loss run request letter allows you to request copies of "
    "loss history directly from the carrier even if you are not the current agent. A no "
    "known loss letter confirms a business has not experienced any claims to their knowledge "
    "and can be used where the client verbally confirms they have had no claims and cannot "
    "get a copy of their loss runs from a carrier or agent. Both alternatives require the "
    "letter to be created on the client's letterhead and signed by the owner of the company "
    "in order to be valid.",
    ["c0107"], GL, "scenario"))

# ---------------------------------------------------------------- c0108 GL
add(make(
    "What do the columns on a General Liability loss run mean?",
    "The claim number is the unique identifier assigned to each claim, the date of loss is "
    "when the injury or property damage occurred, and the date reported is when the claim "
    "was first reported to the carrier. The claimant name is the third party who experienced "
    "the bodily injury or property damage, the description is a brief account of the nature "
    "of the injury or property damage, and the claim status indicates whether the claim is "
    "open or closed.",
    ["c0107", "c0108"], GL, "definition"))

add(make(
    "What is the difference between reserves, paid amount and total incurred on a loss run?",
    "Reserves are the amount set aside to cover the estimated future costs of the claim, "
    "while the paid amount is the actual amount that has been paid out for the claim. "
    "Total incurred is the total amount of money that has been both paid out and reserved "
    "for the claim. Separately, expenses are any legal fees or costs associated with the "
    "claim, and subrogation is any money recovered through subrogation efforts.",
    ["c0108"], GL, "compare"))

add(make(
    "How recent do loss runs need to be for underwriting?",
    "The valuation date is the date the loss runs were received and last updated from the "
    "carrier, and loss runs provided to underwriting should be valued no more than 30 to 60 "
    "days. Anything older than that will generally need to be re-requested from the carrier.",
    ["c0108"], GL, "numeric"))

add(make(
    "Does it matter whether a claim is open or closed when I'm shopping the account?",
    "Yes, the distinction is essential when analyzing loss runs. Closed claims are those "
    "that have been settled and fully paid out and will no longer have ongoing costs or "
    "liabilities associated with them. Open claims are still active and likely to have "
    "ongoing costs, so they negatively impact the quoted premium because they indicate a "
    "higher risk of future payouts, and underwriters are likely to offer higher premium, "
    "no additional credits, or even decline altogether when open claims are present.",
    ["c0108"], GL, "compare"))

# ---------------------------------------------------------------- c0109 GL
add(make(
    "My submission has an open claim on the loss run. What can I do to improve the pricing?",
    "Contact the carrier's claims adjuster for any open claims and request a status update "
    "including the reasons the claim is remaining open, and for closed claims with "
    "significant payouts, ask the adjuster to provide the detail of the claim. Then discuss "
    "the claim scenarios with the client to understand their perspective and ask whether "
    "risk management techniques or safety practices have been implemented to prevent future "
    "claims. Sharing this information with the underwriter can help strengthen your "
    "submission and secure more favorable pricing.",
    ["c0109"], GL, "scenario"))

# ---------------------------------------------------------------- c0110 GL
add(make(
    "What are the steps in the marketing process for a GL submission?",
    "The overview of the marketing process is to determine whether you are quoting General "
    "Liability as a stand-alone or as a package, understand the marketplace, create a "
    "marketing strategy, send the submission to an underwriter, rate online, and then "
    "review and compare the quotes you receive.",
    ["c0110"], GL, "workflow"))

add(make(
    "What coverages are commonly packaged with General Liability?",
    "General Liability can be quoted by itself as a stand-alone policy, but it is common "
    "for other coverages to be packaged together on the same policy. The most common are "
    "Employee Benefits Liability, Professional Liability, Employment Practices Liability, "
    "Hired/Non-Owned Auto Liability, Cyber Liability, and Property. Be sure to gather "
    "underwriting information for any other coverage being quoted alongside General "
    "Liability, and pay special attention to their different policy forms, limits and "
    "deductibles.",
    ["c0110"], GL, "compare"))

add(make(
    "What is an admitted carrier?",
    "Admitted carriers, also known as the standard or voluntary marketplace, are insurance "
    "companies that have been granted a license by the state's insurance department to write "
    "policies in that state. They provide added protection to policyholders because they are "
    "backed by the state's guarantee fund to protect from insolvency.",
    ["c0110"], GL, "definition"))

# ---------------------------------------------------------------- c0111 GL
add(make(
    "Admitted versus non-admitted carrier, what's the difference and when do I use a non-admitted market?",
    "Admitted carriers are licensed by the state's insurance department and are backed by "
    "the state's guarantee fund to protect from insolvency. Non-admitted carriers, also "
    "called surplus lines carriers, do not have a license but are permitted to write "
    "policies for tougher risks that are unable to be placed with an admitted carrier, and "
    "those policies will have higher rates than the admitted marketplace. You go to the "
    "non-admitted market when the risk cannot be placed with an admitted carrier.",
    ["c0110", "c0111"], GL, "compare"))

add(make(
    "What is a wholesaler and how is it different from a direct contract carrier?",
    "Direct contract carriers are insurance companies with whom an agency has established "
    "direct contractual agreements, and they may include both admitted and non-admitted "
    "carriers; the agency has a direct relationship and can quote and place coverage "
    "directly without the need for intermediaries. Wholesalers are intermediaries or "
    "third-party brokers who do not deal with clients directly but instead only provide "
    "quotes for other agents who need access to carriers outside of the agency's direct "
    "contracts, and they will have access to both admitted and non-admitted carriers.",
    ["c0111"], GL, "compare"))

add(make(
    "How do I build a marketing strategy for a GL account?",
    "Start by creating a list of your direct contract carriers, the carriers you or your "
    "agency are directly contracted with, and approach all of them before submitting through "
    "any wholesaler or other broker. Next, learn the carrier appetites for those direct "
    "contracted carriers so you can narrow down which may be competitive in providing terms "
    "and which may decline because the risk falls outside their guidelines. A well-defined "
    "strategy helps focus efforts, maximize efficiency, and increase the chances of securing "
    "the most suitable carriers for clients.",
    ["c0111"], GL, "workflow"))

add(make(
    "Will every carrier quote a stand-alone General Liability policy?",
    "No. Many carriers will not provide quotes for stand-alone General Liability policies "
    "and require either that other coverages be quoted together as part of a package, or "
    "that individual policies be written with the same carrier. This is an example of carrier "
    "appetite, which comes with time and experience; it is good practice to reach out to all "
    "carriers or underwriters available to you initially in order to begin learning.",
    ["c0111", "c0112"], GL, "scenario"))

# ---------------------------------------------------------------- c0112 GL
add(make(
    "Why do I need to get my GL submission out to carriers quickly?",
    "You secure the marketplace by sending or rating your submission with all carriers on "
    "your list as soon as possible, because the carrier will only recognize one agent per "
    "client as being authorized to obtain quotes for that policy year. Submitting your "
    "applications quickly is important to prevent other agents from blocking you from the "
    "marketplace.",
    ["c0112"], GL, "workflow"))

add(make(
    "What documents go in the email when I send a GL submission to an underwriter?",
    "The email should include the Acord applications and 3 to 5 years of loss runs or claim "
    "history. That said, most carriers allow online quoting for small business accounts and "
    "you should use that method where possible, since it is a faster way of securing your "
    "submission with the carrier.",
    ["c0112"], GL, "form"))

# ---------------------------------------------------------------- c0113 GL
add(make(
    "What should I write in the cover note when emailing a submission to an underwriter?",
    "Write a comprehensive description of the business including all operations, services "
    "and products sold, the number of years in business or the owner's years of industry "
    "experience, the list of coverages you are seeking quotes for, the reasons the insured "
    "is shopping coverage, the claims experience, the target or expiring pricing if "
    "applicable, and the date you wish to receive the quote back. Providing these details "
    "helps underwriters better understand the risk, prioritize your submission, and "
    "increases the likelihood of receiving additional credits if requested.",
    ["c0113"], GL, "workflow"))

add(make(
    "It's my first time quoting on a carrier's online platform. How do I learn it?",
    "Each carrier platform and rating system varies in how to rate, apply credits, or answer "
    "underwriting questions, so the best method for learning is through the carrier itself. "
    "Most carrier agent portals contain basic training webinars on how to rate policies "
    "online, and if you cannot find one, you can ask your agency to help arrange training "
    "from the underwriter or marketing representative. You can then record those sessions to "
    "use as reference later.",
    ["c0113"], GL, "workflow"))

# ---------------------------------------------------------------- c0114 GL
add(make(
    "What add-on coverages should I watch for when rating GL online?",
    "Add-on coverages such as Employee Benefits Liability, Hired/Non-Owned Auto, and "
    "Employment Practices Liability must be manually added inside the carrier rating system "
    "if they are desired. If prior coverage is already in place on the expiring policy, be "
    "mindful of whether it sits on a claims-made policy form and make sure to include the "
    "retroactive coverage date in order to avoid gaps in coverage or denial of claims.",
    ["c0114"], GL, "endorsement"))

add(make(
    "Should I pick blanket or scheduled Additional Insured when quoting?",
    "Choose the blanket option by default for endorsements such as Additional Insured, "
    "Waiver of Subrogation, or Primary and Non-Contributory. The exception is when you have "
    "a prior policy with scheduled endorsements for specific entities, in which case you "
    "follow the expiring schedule.",
    ["c0114"], GL, "endorsement"))

add(make(
    "What is a carrier enhancement endorsement and should I include it?",
    "Carrier enhancement endorsements offer a way to broaden coverage for the client for "
    "very little premium, and many of them already include add-on coverages such as "
    "Hired/Non-Owned Auto, or blanket Additional Insured, Waiver of Subrogation, and Primary "
    "and Non-Contributory wording. By default it is good practice to include the highest "
    "level of enhancement endorsement so you present the client the best coverage the "
    "carrier offers and avoid gaps in coverage; it can always be downgraded or removed if "
    "the client chooses.",
    ["c0114"], GL, "endorsement"))

# ---------------------------------------------------------------- c0115 GL
add(make(
    "Two carriers quoted very different GL premiums. What should I check?",
    "Price differences can come from many factors, so it is good practice to build a "
    "side-by-side comparison. Review the correct insured information such as named insured, "
    "mailing address and location address, the class codes and rates used, and the rating "
    "exposures applied. Also compare the policy form type, limits, deductibles, whether the "
    "carrier is admitted or non-admitted, carrier enhancement endorsements, add-on "
    "coverages, and special endorsements.",
    ["c0114", "c0115"], GL, "scenario"))

add(make(
    "One carrier used a different class code than the other. What do I do?",
    "While rates will vary by carrier, it is possible for one carrier to use a different "
    "class code than another, which results in a difference in premium. These should be "
    "reviewed with the underwriter to ensure a mistake was not made in the rating process.",
    ["c0115"], GL, "scenario"))

add(make(
    "One quote rates on square footage and the other on sales. Which is better for the client?",
    "It is generally a better deal for the insured to go with the carrier rating premium "
    "based on square footage. Policies rated on sales or payroll are generally audited, and "
    "since both exposures tend to increase each year for an insured, their premium will "
    "continue to increase. A policy rated on square footage will have minimal premium "
    "increases unless locations are added or removed.",
    ["c0115"], GL, "compare"))

add(make(
    "Claims-made is cheaper than the occurrence quote. Is that the better buy?",
    "Not necessarily. A claims-made form will generally be cheaper initially than an "
    "occurrence form, but it ends up being more expensive in the end for the insured when "
    "they need to purchase an Extended Reporting Period after terminating the policy, or "
    "they risk a gap in coverage resulting in denied claims. Policy form type is one of the "
    "factors you specifically compare when reviewing quotes side by side.",
    ["c0115"], GL, "compare"))

add(make(
    "When should a General Liability policy carry a deductible?",
    "Deductibles should only be used for larger or complex risks, or in cases with high "
    "claim frequency and/or severity. In the cases where deductibles do apply, the higher "
    "the deductible the lower the premium, which can itself be a reason one quote prices "
    "differently from another.",
    ["c0115"], GL, "numeric"))

# ---------------------------------------------------------------- c0116 GL
add(make(
    "Do blanket endorsements change the premium much?",
    "Blanket endorsements are usually a flat charge, so premiums can vary simply because "
    "some quotes include them while others do not. Add-on coverages like Employee Benefits "
    "Liability, Hired or Non-Owned Auto, or Employment Practices Liability also affect "
    "premium, so premium will be higher for the quotes that include them.",
    ["c0116"], GL, "endorsement"))

add(make(
    "The quotes I got aren't apples to apples. What now?",
    "Once you have identified the reasons for the pricing differences, you have the option "
    "to go back to the underwriters and ask them to revise or match terms so that all "
    "options are the same and you can make a proper pricing comparison. For new business, "
    "once you have compared the quotes and made any necessary revisions to present similar "
    "coverage from all carriers, you can properly compare pricing to determine the best "
    "options.",
    ["c0116"], GL, "workflow"))

add(make(
    "What is an Estimated Renewal Target Premium?",
    "It is a benchmark figure used on renewals to evaluate how competitive the quotes you "
    "receive are. If you have access to the expiring policy, you estimate what a good "
    "premium would be by calculating the change in renewal exposure and adding that to the "
    "expiring premium. The first step is to review the expiring policy to determine the "
    "classification rating basis category and its exposure, for example $5,000,000 in sales.",
    ["c0116"], GL, "definition"))

# ---------------------------------------------------------------- c0117 GL
add(make(
    "Show me how to calculate an Estimated Target Renewal Premium.",
    "Take the renewal exposure value for the rating category and subtract the expiring "
    "exposure value to get the difference, then divide that difference by the expiring "
    "exposure to get the change in renewal exposure. Using the training example, renewal "
    "sales of $5,500,000 minus expiring sales of $5,000,000 is $500,000, and $500,000 "
    "divided by $5,000,000 is .10, or 10%. Apply that 10% to the expiring premium: an "
    "expiring premium of $12,500 times .10 is $1,250, and $12,500 plus $1,250 gives $13,750 "
    "as the Estimated Target Renewal Premium.",
    ["c0116", "c0117"], GL, "numeric"))

add(make(
    "I calculated a target renewal premium of $13,750 and the quote came back higher. What does that tell me?",
    "If the premium is higher than $13,750 it would be considered a rate increase and you "
    "should ask the underwriter for credits. If the premium comes in below $13,750 it would "
    "be considered a competitive quote. The target is only a benchmark for evaluating the "
    "competitiveness of quotes as you move through your marketing process.",
    ["c0117"], GL, "scenario"))

add(make(
    "Is there a limit on when I can use the renewal target premium method?",
    "Yes. The method can only be applied if the account loss ratio is 50% or less. Outside "
    "of that, the calculation would not serve as a reliable benchmark for judging whether a "
    "renewal quote is competitive.",
    ["c0117"], GL, "numeric"))

# ---------------------------------------------------------------- c0118 GL
add(make(
    "Work the practice problem: GL expiring premium $14,800 on $6,800,000 in sales, renewal sales of $12,000,000. What is the target renewal premium?",
    "The Estimated Target Renewal Premium is $26,048. Renewal sales of $12,000,000 minus "
    "expiring sales of $6,800,000 gives a difference of $5,200,000; $5,200,000 divided by "
    "$6,800,000 is .76, or a 76% increase in exposure. Applying that to the expiring "
    "premium, $14,800 times .76 is $11,248, and $14,800 plus $11,248 equals $26,048.",
    ["c0117", "c0118"], GL, "numeric"))

add(make(
    "If the carrier quotes exactly the estimated target renewal premium, has the rate gone up?",
    "No. In the training example, if the agency obtained quotes at $26,048 that would be "
    "considered a flat renewal with no increase to rate, because the figure only accounts "
    "for the client's increase in rating exposure, which in that case was a 76% increase in "
    "sales for the upcoming year. It remains an estimated target, not a guaranteed price.",
    ["c0118"], GL, "scenario"))

# ---------------------------------------------------------------- c0119 GL
add(make(
    "What activities make up the GL policy servicing cycle?",
    "The servicing activities performed throughout the life of a General Liability policy "
    "cycle are binding coverage, policy administration, certificate issuance, endorsements, "
    "policy renewal, and special servicing.",
    ["c0118", "c0119"], GL, "workflow"))

add(make(
    "What are the best practices for binding a General Liability policy?",
    "Policy binding is the process of confirming policy terms, preparing necessary "
    "documentation, binding coverage with the carrier, and coordinating policy issuance. "
    "Confirm the effective date for binding along with the preferred billing method and "
    "schedule, review all policy terms, coverages, limits, deductibles and special "
    "endorsements to be bound for accuracy, and review any carrier quote subjectivities "
    "needed in order to bind. Then prepare and send for client signature all necessary "
    "documents such as Acord applications, supplemental applications, the EFT set-up form, "
    "and terrorism rejection forms, upload or email all applicable documents requesting "
    "coverage be bound via email or the online carrier portal, and set a reminder to follow "
    "up for the policy from the carrier.",
    ["c0119"], GL, "workflow"))

add(make(
    "What documents does the client have to sign at binding?",
    "Prepare and send for client signature all necessary documents, which typically include "
    "the Acord applications, any supplemental applications, the EFT set-up form, and "
    "terrorism rejection forms. You should also review any carrier quote subjectivities that "
    "are required in order to bind coverage.",
    ["c0119"], GL, "form"))

add(make(
    "I just got the policy back from the carrier. What do I check?",
    "Carriers usually issue the policy automatically from their system and email it within a "
    "few business days. Review the policy thoroughly for accuracy against the bound quote or "
    "binder information, checking named insureds, locations, limits, deductibles, "
    "classifications, rating exposures, and any special endorsements.",
    ["c0119"], GL, "workflow"))

# ---------------------------------------------------------------- c0120 GL
add(make(
    "Do I still need to review the policy if it downloads into the agency management system?",
    "Yes. It is common for carriers to download policy information directly into the agency "
    "management system for most small to mid-size accounts, but you should review that "
    "information to ensure the download captured all of the policy information and "
    "underwriting details. If the policy does not download, you will need to update the "
    "policy header manually. Once you have confirmed the policy is accurate, send it to the "
    "client electronically and attach the record of sending to the agency management system.",
    ["c0120"], GL, "workflow"))

add(make(
    "What do I check on a General Liability certificate of insurance?",
    "Review the producer/agent information, the named insured, and the location address, "
    "which is not the mailing address and should evidence the location to which coverage "
    "applies. Confirm the insurer information is the underwriting company rather than the "
    "parent name of the carrier with a matching NAIC number, show evidence of Additional "
    "Insured and Waiver of Subrogation with a checkmark or \"Y\" in the field, and enter the "
    "policy number with effective and expiration dates. Then check the appropriate box for "
    "occurrence or claims-made policy form and for how the aggregate applies, complete the "
    "limits for all coverages, and finish with the certificate holder name and address and "
    "the electronic signature of a licensed producer.",
    ["c0120"], GL, "form"))

add(make(
    "How does the certificate show the way the aggregate applies?",
    "There is a box on the certificate to check for how the aggregate applies: per policy, "
    "per location, or per project. A separate box is checked to show whether the policy form "
    "is occurrence or claims-made. The General Liability certificate is issued on the Acord "
    "25 form.",
    ["c0120"], GL, "form"))

add(make(
    "A coverage line is excluded from the policy. How do I show that on the certificate?",
    "Complete the limits for all coverages, and if there are any that are excluded from the "
    "policy, note so next to the appropriate coverage line. Any special waiver, Additional "
    "Insured or other wording is written in the Description of Operations box if it applies.",
    ["c0120"], GL, "form"))

# ---------------------------------------------------------------- c0121 GL
add(make(
    "How do I process a General Liability endorsement?",
    "Receive the request from the client for changes to the policy, such as coverages, "
    "adding waivers or additional insured endorsements, locations, or rating exposures. "
    "Request the change from the carrier including the effective date and the specifics of "
    "the coverage or rating factor changes, which can be emailed to the carrier endorsement "
    "department or underwriter or ordered online through the carrier portal. Follow up with "
    "the carrier if the endorsement is not received within 30 days or if it is unavailable "
    "on the portal, check the endorsement for accuracy, update the agency management system "
    "including coverages and billing, and send the endorsement to the client with an "
    "explanation of what changed including premium, attaching the correspondence to the "
    "agency management system.",
    ["c0121"], GL, "workflow"))

add(make(
    "How long do I wait before chasing a carrier for an endorsement?",
    "Follow up with the carrier on the status of the endorsement if it is not received "
    "within 30 days, or sooner if it is unavailable on the carrier portal. This follow-up "
    "timeframe is the same best practice used on both General Liability and Employment "
    "Practices Liability endorsements.",
    ["c0101", "c0121"], GL, "numeric"))

add(make(
    "When should I start the General Liability renewal process?",
    "The renewal process should be initiated proactively around 90 days in advance of the "
    "policy expiration. The policy renewal process refers to the series of activities and "
    "procedures undertaken to review, evaluate, and extend or re-market an existing "
    "insurance policy for a client, starting with obtaining and evaluating 3 to 5 years of "
    "loss history if available or applicable.",
    ["c0121"], GL, "numeric"))

# ---------------------------------------------------------------- c0122 GL
add(make(
    "Our GL is claims-made. What extra conversation do I need at renewal?",
    "If General Liability is on a claims-made policy form, discuss with the client whether "
    "there were any incidents that occurred during the year which could possibly turn into a "
    "claim in the future. If so, those should be reported to the carrier prior to expiration. "
    "Even if incidents have been reported throughout the year, it is best practice to review "
    "and discuss with the client one last time before policy expiration.",
    ["c0121", "c0122"], GL, "scenario"))

add(make(
    "Why does incident reporting matter so much on a claims-made policy?",
    "Reporting incidents is crucial because it could be a determination of coverage or "
    "determine which policy year the claim is filed under. Ideally all claims should be "
    "filed in the year they occur, but since claims-made policies wait for a formal written "
    "claim such as a lawsuit or legal notice to trigger coverage, it is important to file "
    "the incidents in the year they occur so the claim is processed under the proper year.",
    ["c0122"], GL, "scenario"))

add(make(
    "What does the agency do with an incident the insured reports mid-term?",
    "The insured should be instructed to report any incident they feel may turn into a formal "
    "claim at a later date to the agency throughout the year. The agency then reports the "
    "incident to the carrier and keeps a record of it inside the agency management system "
    "for future reference in the event the incident does turn into a claim later. On "
    "claims-made and reported policy forms, most agents will submit the incident to the "
    "carrier regardless, in order to obtain a formal acceptance or declination of coverage "
    "in case there was incident reporting wording overlooked within the policy.",
    ["c0122"], GL, "workflow"))

# ---------------------------------------------------------------- c0123 GL
add(make(
    "How does claim reporting differ between occurrence, claims-made and reported, and claims-made incident sensitive forms?",
    "On an occurrence form, claims are reported for the policy year in which the injury or "
    "loss occurred, regardless of when they are reported. On a claims-made and reported form, "
    "claims must occur and be reported in the same policy year, though if a claim is received "
    "in a following policy year you may report it to the current carrier if the policy shows "
    "evidence of retroactive coverage and the loss occurred after the retroactive date shown "
    "on the declarations page. On a claims-made incident sensitive form, the claim is first "
    "reviewed to see whether the incident was previously reported to the current or past "
    "carrier; if it was, the claim is reported to that carrier under the policy term when the "
    "incident was first reported, and if not, it is filed under the current policy term "
    "provided the loss occurred after the retroactive date.",
    ["c0123"], GL, "compare"))

add(make(
    "Who reports a General Liability claim, the insured or the agent?",
    "General Liability claims are normally reported by the insured to the agent initially. "
    "The agent then reports the claim to the insurance carrier and begins facilitating the "
    "claims process. The important detail to pay attention to is the policy form, whether it "
    "is an occurrence form, claims-made and reported, or claims-made incident sensitive.",
    ["c0123"], GL, "workflow"))

add(make(
    "A claim came in a year after the loss and we're on a claims-made and reported form. What do I do?",
    "You may report it to the current carrier if the policy shows evidence of retroactive "
    "coverage and the loss occurred after the retroactive date shown on the declarations "
    "page. If you are unsure, most agents will submit to the carrier regardless in order to "
    "obtain a formal acceptance or declination of coverage.",
    ["c0123"], GL, "scenario"))

add(make(
    "Which General Liability policies get audited?",
    "Policies that are rated based on payroll or sales revenue are likely to be audited, "
    "depending on the size of the account. Policies that are rated on square footage are "
    "never audited. Final audit processing is a special servicing task and will vary "
    "depending on the client's operations, rating exposures and carrier guidelines.",
    ["c0123"], GL, "exclusion"))

# ---------------------------------------------------------------- c0124 GL
add(make(
    "What happens during a General Liability final audit?",
    "You obtain proof of payroll or sales revenue for the specific policy term and turn it "
    "in to the carrier. Any difference between the estimated figures and the audited figures "
    "will result in either an additional premium or a return premium.",
    ["c0124"], GL, "workflow"))

add(make(
    "My client's actual sales came in below the estimate on the policy. What happens at audit?",
    "Any difference between the estimated figures and the audited figures results in either "
    "an additional or a return premium, so an actual exposure lower than the estimate would "
    "produce a return premium. To process the audit you obtain proof of payroll or sales "
    "revenue for the specific policy term and turn it in to the carrier.",
    ["c0124"], GL, "scenario"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

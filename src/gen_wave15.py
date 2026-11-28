"""Wave 15: Workers Compensation (c0350-c0373).

Sources: "WC - Training - Part 1 Coverage Fundamentals", "WC - Training -
Part 2 Account Management" and "WC Training - NCCI Class Code Look Up".

c0351 and the back half of c0370 are course wrap-up / congratulations slides
with no teachable content; c0351 is skipped entirely. State payroll
minimums, the "premium below $5,000" loss-run waiver threshold and the
worked renewal-premium dollar figures in c0365 (which are internally
inconsistent in the deck) are deliberately not used as answer content.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make  # noqa: E402

WAVE = "15"
WC = "Workers Compensation"
R = []
add = R.append

# ---------------------------------------------------------------- c0350
add(make(
    "What is a schedule credit or debit on a workers compensation policy?",
    "A schedule credit or debit is additional credit or debit added to a "
    "workers compensation policy at the underwriter's discretion. It sits "
    "alongside the other premium adjustments the deck lists, such as the "
    "experience modification and state surcharges, and because it is "
    "discretionary it is the lever an agent can ask an underwriter to pull "
    "when seeking better pricing.",
    ["c0350"], WC, "definition"))

add(make(
    "How does the experience modification change premium, and what is the pivot point?",
    "The experience modification applies additional debits or credits "
    "depending on the number of points the modifier sits above or below 1.00. "
    "A modifier above 1.00 generates a debit that raises premium, and one "
    "below 1.00 generates a credit that lowers it, with the size of the "
    "adjustment driven by how far from 1.00 the account falls.",
    ["c0350"], WC, "numeric"))

add(make(
    "What are the primary rating factors that drive a workers comp premium?",
    "The deck lists eight primary rating factors: business "
    "operations/classification code, location of operations, payroll, "
    "employee job duties and payroll classification, owner/officer exclusion, "
    "claims history, the experience rating modification (ERM), and other "
    "carrier rating factors. Rates themselves are set annually by NCCI (the "
    "National Council on Compensation Insurance) or the state regulatory "
    "bureau for each industry classification and assigned to four-digit "
    "classification codes that carriers use for rating.",
    ["c0350"], WC, "definition"))

add(make(
    "Why is the premium shown on a new workers comp policy only an estimate?",
    "Because the payroll figure used for each classification at the time of "
    "quoting is itself an estimate. The final premium is only determined "
    "after the policy has expired and an audit of the actual payrolls used "
    "for each classification has been completed, so the issued premium should "
    "always be treated as provisional.",
    ["c0350"], WC, "workflow"))

add(make(
    "What is a surcharge on a workers comp policy?",
    "A surcharge is state specific and is calculated by applying a percentage "
    "or a flat fee to the premium based on specific risk factors tied to the "
    "insured's operations or claims history, such as high frequency or "
    "severity of claims. Because it is state specific, whether and how it "
    "applies depends on where the operations are located.",
    ["c0350"], WC, "definition"))

# ---------------------------------------------------------------- c0352
add(make(
    "What goes into a complete workers comp submission?",
    "A complete submission has three components: gathered client underwriting "
    "information, completed applications, and claim history or loss runs. The "
    "submission acts as a representation of the client's profile and desired "
    "coverage, and building it properly does more than produce accurate "
    "quotes, it also improves underwriter response and interest.",
    ["c0352"], WC, "workflow"))

add(make(
    "What business details do I need to collect before I can quote workers comp?",
    "You need the legal name of the business, mailing address, physical "
    "location address if it differs, phone number, email address, and the "
    "date the business was established. The EIN is mandatory in order to "
    "quote. Gathering this fully up front helps determine the appropriate "
    "coverage to quote, rate the account properly and answer underwriting "
    "questions for best pricing, and it is also best practice for entering or "
    "updating client data in the agency management system.",
    ["c0352"], WC, "form"))

# ---------------------------------------------------------------- c0353
add(make(
    "What employee information does an underwriter need for a workers comp quote?",
    "You need the total number of employees, both full-time and part-time, "
    "plus 1099 workers, seasonal employees and volunteers, together with their "
    "job duties so each can be properly classified, and the estimated annual "
    "payroll for each classification. On the ownership side you also need the "
    "name and contact information for all business owners and partners along "
    "with the ownership percentage breakdown for each.",
    ["c0353"], WC, "workflow"))

add(make(
    "How many years of loss runs should I ask a client for on a workers comp submission?",
    "Formal loss runs from the prior and current carriers should cover three "
    "to five years minimum, though the number can vary based on the "
    "complexity and size of the account. They must be formal loss runs from "
    "the carrier, not a client summary, and an experience modification "
    "worksheet should be collected as well where one applies.",
    ["c0353"], WC, "numeric"))

add(make(
    "What limit should I be quoting for a small business workers comp policy?",
    "A $500,000 limit is described as standard for small to medium sized "
    "businesses, but you should refer to the client's existing coverage or "
    "confirm whether any contract requirements apply that call for higher "
    "limits. Contractual obligations are the usual reason an account needs "
    "more than the standard limit.",
    ["c0353"], WC, "numeric"))

add(make(
    "Besides the application, what else should I ask a client for when preparing a submission?",
    "Ask for the desired policy term effective date, a copy of the existing "
    "policy if available, and any additional coverages or endorsements needed "
    "such as Stop-Gap Liability, Waivers of Subrogation or Owner/Officer "
    "Exclusions. Optionally, a copy or brief description of the client's "
    "safety and risk management practices is useful, though that is normally "
    "only required for complex accounts or accounts with severe claim history.",
    ["c0353"], WC, "form"))

# ---------------------------------------------------------------- c0354
add(make(
    "Which ACORD form is the workers comp application?",
    "The ACORD 130 is the standard application form used when preparing a "
    "workers compensation submission, and it can be generated by almost any "
    "agency management system once the general client information has been "
    "entered. It should be filled out thoroughly with every question "
    "answered; if you worked through the underwriting information checklist "
    "first, you will already have everything needed to complete it.",
    ["c0354"], WC, "form"))

add(make(
    "The carrier portal lets me rate without an application, so why bother with the ACORD 130?",
    "Two reasons. Completing the ACORD 130 ensures you have all of the client "
    "information needed to answer the carrier's underwriting questions, and "
    "most carriers will require a signed ACORD 130 in order to bind coverage "
    "even though their online rating platforms allow initial quoting without "
    "one. So it is best practice to complete it as part of the submission "
    "process regardless of how you rate.",
    ["c0354"], WC, "form"))

add(make(
    "When would a carrier want a supplemental application on top of the ACORD 130?",
    "For larger sized accounts, or for industries with higher risk hazards, a "
    "carrier may require a separate supplemental application to obtain more "
    "detailed information about exposures and account risk. You normally do "
    "not have to anticipate this, as a carrier underwriter will typically "
    "advise that it is needed after you have sent in your initial submission.",
    ["c0354"], WC, "scenario"))

# ---------------------------------------------------------------- c0355
add(make(
    "What is a loss run and what does it tell an underwriter?",
    "A loss run is a report that provides a detailed history of the claims "
    "filed by a business, including claim dates, descriptions and associated "
    "costs. It gives the carrier a high-level idea of how safely the business "
    "runs its operations and helps identify patterns and trends the business "
    "may need risk management guidance on, which lets the underwriter assess "
    "the risk profile and set appropriate coverage and pricing.",
    ["c0355"], WC, "definition"))

add(make(
    "How many years of loss runs do carriers prefer to see on a workers comp account?",
    "As a standard, carriers prefer to review five years of loss runs where "
    "they are applicable, in order to properly underwrite and rate the policy "
    "premium. The number of years can be more or less depending on the size "
    "and complexity of the account.",
    ["c0355"], WC, "numeric"))

add(make(
    "My client has no loss runs at all. Can I still get workers comp coverage?",
    "Possibly, because there are instances where loss runs do not apply or "
    "are not needed, including where the company never needed or carried "
    "prior coverage, where the company is newly formed with no prior history, "
    "and where the business is small and the premium falls below a carrier's "
    "threshold. Keep in mind that although most carrier online rating systems "
    "let you request a quote without loss runs, they will often require "
    "copies in order to bind coverage.",
    ["c0355"], WC, "scenario"))

# ---------------------------------------------------------------- c0356
add(make(
    "How do I get loss runs when I am not the agent of record?",
    "For new business you would ask the client to obtain copies of their loss "
    "history from their current agent, and by law the other agent must "
    "provide copies to the client within 30 days of the request. For renewals "
    "where you are already the agent of record it is simpler: request copies "
    "from the carrier website through the agent portal, or email the "
    "underwriter directly. The agent of record is the currently authorized "
    "agent or broker officially designated as the representative for the "
    "policyholder.",
    ["c0356"], WC, "workflow"))

add(make(
    "What is the difference between a loss run request letter and a no known loss letter?",
    "A loss run request letter allows you to request copies of loss history "
    "directly from the carrier even when you are not the current agent, so it "
    "produces actual carrier records. A no known loss letter instead confirms "
    "that the business has not experienced any claims to its knowledge, and "
    "is used when the client verbally confirms there have been no claims but "
    "cannot get a copy of loss runs from the carrier or agent. Both must be "
    "created on the client's letterhead and signed by the owner of the "
    "company in order to be valid.",
    ["c0356"], WC, "compare"))

add(make(
    "The prior agent will not respond to my client's request for loss runs. What are my options?",
    "There are two alternatives that will also satisfy an underwriter "
    "requirement. You can send a loss run request letter, which lets you "
    "request the loss history directly from the carrier even though you are "
    "not the current agent, or you can use a no known loss letter if the "
    "client confirms they have had no claims. Either letter has to be "
    "prepared on the client's letterhead and signed by the owner of the "
    "company to be valid.",
    ["c0356"], WC, "scenario"))

add(make(
    "Why evaluate a loss run before marketing a submission?",
    "Evaluating a loss run tells you whether you can expect favorable "
    "pricing, whether you should dig for more information about the claims "
    "history, and which carriers are likely to accept the submission. Doing "
    "it before you market means you narrow the carrier list intelligently "
    "rather than discovering the problem after the underwriter does.",
    ["c0356"], WC, "workflow"))

# ---------------------------------------------------------------- c0357
add(make(
    "On a workers comp loss run, what is the difference between the indemnity amount and the medical amount?",
    "The indemnity amount is the portion of the claim payment that "
    "compensates the employee for lost wages, while the medical amount is the "
    "portion that covers medical expenses. They are listed separately on the "
    "loss run alongside the claim number, date of loss, claimant name, "
    "injury or illness description and claim status.",
    ["c0357"], WC, "compare"))

add(make(
    "What is the difference between reserves, paid amount and total incurred on a loss run?",
    "Reserves are the amount set aside to cover the estimated future costs of "
    "the claim, the paid amount is what has actually been paid out so far, "
    "and total incurred is the total of money paid out plus money reserved "
    "for that claim. Total incurred is therefore the figure that reflects the "
    "full expected cost of the claim, not just cash already spent.",
    ["c0357"], WC, "compare"))

add(make(
    "How do I calculate a loss ratio?",
    "Divide total incurred losses by total earned premiums over a specific "
    "period and multiply by 100. For example, if a carrier earned $1,000,000 "
    "in workers compensation premiums over a year and incurred $500,000 in "
    "losses from claims during the same period, the loss ratio is ($500,000 / "
    "$1,000,000) x 100, which is 0.5 x 100, or 50%. Calculating this gives "
    "you a quick read on what premiums to expect when you are building a "
    "submission for an account with frequent or severe claim history.",
    ["c0357", "c0358"], WC, "numeric"))

add(make(
    "What other cost items show up on a workers comp loss run besides the claim payments?",
    "A loss run also shows legal expenses, meaning any legal fees or costs "
    "associated with the claim, and investigation costs related to "
    "investigating it. It will also show subrogation recoveries, which is any "
    "money recovered through subrogation efforts, and claim notes containing "
    "additional details or comments on the claim.",
    ["c0357"], WC, "definition"))

# ---------------------------------------------------------------- c0358
add(make(
    "What loss ratio are carriers targeting when they underwrite workers comp premium?",
    "In general, carriers underwrite premium to target a maximum loss ratio "
    "between 50% and 60% in order to remain profitable. You can calculate the "
    "loss ratio for a single policy year, or combine multiple years to show "
    "the history of account performance when you have both the claim history "
    "and the premium information.",
    ["c0358"], WC, "numeric"))

add(make(
    "Why do open claims hurt my client's workers comp quote more than closed ones?",
    "Closed claims have been settled and fully paid out and will no longer "
    "have ongoing costs or liabilities attached to them, so their cost is "
    "known. Open claims are still active and likely to have ongoing costs, "
    "which signals a higher risk of future payouts, so they negatively affect "
    "the quoted premium. With open claims present, underwriters are likely to "
    "offer higher premium, withhold additional credits, or decline the "
    "account altogether.",
    ["c0358"], WC, "compare"))

# ---------------------------------------------------------------- c0359
add(make(
    "What is the difference between an admitted and a non-admitted carrier?",
    "An admitted carrier, also called the standard or voluntary marketplace, "
    "has been granted a license by the state's insurance department to write "
    "policies in that state, and it gives policyholders added protection "
    "because it is backed by the state's guarantee fund against insolvency. A "
    "non-admitted or surplus lines carrier does not hold that license but is "
    "permitted to write tougher risks that cannot be placed with an admitted "
    "carrier, and those policies carry higher rates.",
    ["c0359"], WC, "compare"))

add(make(
    "What is the difference between a direct contract carrier and a wholesaler?",
    "A direct contract carrier is one the agency has established a direct "
    "contractual agreement with, so the agency can place coverage with it "
    "without an intermediary; direct contract carriers can be either admitted "
    "or non-admitted. A wholesaler is an intermediary or third-party broker "
    "that does not deal with clients directly and instead provides quotes for "
    "other agents who need access to markets outside their direct contracts, "
    "with access to both admitted and non-admitted carriers.",
    ["c0359"], WC, "compare"))

# ---------------------------------------------------------------- c0360
add(make(
    "What is the assigned risk pool and how do I submit to it?",
    "The assigned risk pool, also called the assigned risk marketplace, is a "
    "mechanism used by states to provide workers compensation coverage to "
    "businesses that cannot obtain coverage in the voluntary marketplace or "
    "through any other avenue. Applications are submitted online through the "
    "NCCI website or through the appropriate state regulatory rating bureau.",
    ["c0360"], WC, "definition"))

add(make(
    "Which states are monopolistic for workers compensation?",
    "The four monopolistic states are North Dakota, Ohio, Washington and "
    "Wyoming. In a monopolistic state the state itself is the sole provider "
    "of workers compensation coverage, so businesses must apply directly to "
    "and purchase from a state-run fund rather than from an agent or a "
    "private carrier, and the state sets rates and handles claims.",
    ["c0360"], WC, "numeric"))

add(make(
    "A client is opening a location in Ohio and wants me to quote their workers comp. What do I tell them?",
    "Ohio is one of the four monopolistic states, along with North Dakota, "
    "Washington and Wyoming, which means the state is the sole provider of "
    "workers compensation coverage there. The client has to apply directly to "
    "and buy from the state-run fund; independent agents have no access for "
    "quoting purposes and do not provide services or oversee the program.",
    ["c0360"], WC, "scenario"))

add(make(
    "How should I build a marketing strategy for a workers comp account?",
    "Start by creating a list of your direct contract carriers, since those "
    "are the carriers you or your agency are directly contracted with and are "
    "the preferred markets to approach first for all quoting. Then learn each "
    "carrier's appetite by understanding their guidelines, preferred "
    "industries and strengths, which you build over time through experience, "
    "by asking your underwriter, or by reviewing carrier guidelines online "
    "through the agent portal. A well-defined strategy focuses effort, "
    "maximizes efficiency and improves the chance of securing the most "
    "suitable carrier for the client.",
    ["c0360", "c0361"], WC, "workflow"))

# ---------------------------------------------------------------- c0361
add(make(
    "Why do I need to get my workers comp submission out to carriers quickly?",
    "Because a carrier will only recognize one agent per client as authorized "
    "to obtain quotes for that policy year. Sending or rating your submission "
    "with all carriers on your list as soon as possible secures the "
    "marketplace and prevents another agent from blocking you out of those "
    "markets.",
    ["c0361"], WC, "workflow"))

add(make(
    "What do I attach when emailing a workers comp submission to an underwriter?",
    "The email should include the ACORD 130 application, three to five years "
    "of loss runs or claim history, and the experience modification worksheet "
    "for the upcoming year if one applies. For small business accounts, "
    "though, most carriers allow online quoting and you should use that route "
    "when possible as a faster way of securing the submission with the "
    "carrier.",
    ["c0361"], WC, "form"))

add(make(
    "What should the cover note on a submission email to an underwriter say?",
    "Avoid a vague email saying only \"Please provide Quote\". Write a cover "
    "note with a comprehensive description of the desired coverage, "
    "background on the business owner's industry experience, detailed "
    "insights into all aspects of operations, the reasons for seeking "
    "coverage, the target or expiring pricing if applicable, and the desired "
    "quote deadline. These details help the underwriter understand the risk, "
    "prioritize your submission, and make it more likely you receive "
    "additional credits if you ask for them.",
    ["c0361"], WC, "workflow"))

# ---------------------------------------------------------------- c0362
add(make(
    "I have never rated on this carrier's portal before. How should I learn it?",
    "Learn it through the carrier itself. Most carrier agent portals contain "
    "basic training webinars on how to rate policies online, and if you "
    "cannot find one you can ask your agency to arrange training from the "
    "underwriter or marketing rep, then record those sessions to use as "
    "reference later. Expect differences between platforms, because each "
    "carrier's rating system varies in how you rate, apply credits and answer "
    "underwriting questions.",
    ["c0362"], WC, "workflow"))

# ---------------------------------------------------------------- c0363
add(make(
    "What is a carrier enhancement endorsement on a workers comp quote?",
    "Carrier enhancement endorsements are additional coverage options offered "
    "by the carrier. They are tailored options that differ from carrier to "
    "carrier, so there is no single standard set. If you understand the "
    "client's coverage needs you can review and evaluate them to decide "
    "whether they add value, and if you are unfamiliar with a particular "
    "carrier's options it is worth asking your agency or going back to the "
    "carrier training resources.",
    ["c0363"], WC, "endorsement"))

add(make(
    "My client just started their business this year and the carrier asks for years in business. Can I still quote?",
    "Possibly. Most carrier underwriting guidelines require a business to "
    "have been operational for three years and will decline quotes for new "
    "entities, but the number of years the owner has experience in the "
    "industry can be accepted as the equivalent of years in business and used "
    "to answer that question. So the owner's industry background is what you "
    "should put forward.",
    ["c0363"], WC, "scenario"))

add(make(
    "What happens if I answer no to the formal safety program question on a carrier's underwriting questions?",
    "The carrier will assume the business is high-risk and will deny to "
    "provide a quote. Most businesses will be required to have a safety "
    "program in some form, so this is a question to resolve with the client "
    "before submitting rather than answering no. Carrier underwriting "
    "questions generally mimic the ACORD 130 application, which is a good "
    "reference for the answers and should be available in the agency "
    "management system.",
    ["c0363"], WC, "scenario"))

# ---------------------------------------------------------------- c0364
add(make(
    "Why do carriers ask about a return-to-work program on a workers comp application?",
    "It is a risk management question confirming that if an employee is "
    "injured, the employer will agree to find other light-duty "
    "responsibilities to return the employee to work as soon as possible. "
    "That reduces carrier payouts for lost wages, so ideally the employer "
    "already has such a program in place or will agree to put one in place.",
    ["c0364"], WC, "definition"))

add(make(
    "What lifting limit do carriers prefer to see for service industry accounts?",
    "The general preferred guideline is a maximum lift of 40lbs or less "
    "without a second person or equipment providing assistance. The maximum "
    "capacity for lifting and limited-lift program questions are risk "
    "management questions usually asked of service industries, where the "
    "carrier is assessing the likelihood of injuries from lifting, "
    "particularly back injuries.",
    ["c0364"], WC, "numeric"))

add(make(
    "How do I compare workers comp quotes from several carriers?",
    "Start by checking each quote for accuracy rather than comparing price "
    "first. Confirm all client information and primary rating information "
    "matches across the quotes, including name, locations, limits, estimated "
    "payrolls, EMR and classification codes. If waiver of subrogation or "
    "officer exclusion forms apply, read the Scheduled List of Endorsements "
    "on each quote to confirm they are included. Note any differences and "
    "have the quotes revised as needed. On a highly detailed account a quote "
    "comparison form gives you a visual side-by-side, useful also for "
    "comparing the expiring policy against the quotes received.",
    ["c0364"], WC, "workflow"))

# ---------------------------------------------------------------- c0365
add(make(
    "Is there a way to estimate a fair renewal premium before quotes come back?",
    "Yes, assuming there are no severity issues in the claims and the loss "
    "ratio is below 50%. Pull the expiring policy and total the gross "
    "estimated payroll across all class codes, noting the expiring EMR, then "
    "do the same with the updated gross estimated payrolls and the new EMR. "
    "For each category compute old value minus new value to get the "
    "difference, divide that difference by the old value and multiply by 100 "
    "to express it as a percent change.",
    ["c0365"], WC, "workflow"))

add(make(
    "How do I turn the payroll and EMR percentage changes into an estimated renewal premium?",
    "Add the payroll percent of change to the EMR percent of change to get "
    "the total renewal factor change percent. Multiply that by the expiring "
    "policy premium to get the estimated difference in premium, then add the "
    "estimated difference to the expiring premium to arrive at the total "
    "annualized estimated premium. This deliberately excludes any carrier "
    "rate changes, so it is a benchmark rather than a prediction.",
    ["c0365"], WC, "numeric"))

add(make(
    "The quote came back above my estimated annualized premium. What should I do?",
    "Treat it as high and ask the underwriter for additional credits. The "
    "comparison only holds if the claims history is clean or the loss ratio "
    "is below 50%; on that assumption, a premium above the total annualized "
    "estimated premium is considered too high, while a premium below it is "
    "considered a competitive quote.",
    ["c0365"], WC, "scenario"))

# ---------------------------------------------------------------- c0366
add(make(
    "What are the steps for binding a workers comp policy?",
    "Confirm the effective date for binding along with the client's preferred "
    "billing method and schedule, then review all policy terms, coverages, "
    "limits, deductibles and special endorsements to be bound for accuracy. "
    "Review any carrier quote subjectivities required to bind, prepare and "
    "send all necessary documents for client signature, then send the "
    "applicable documents and request coverage be bound with the carrier by "
    "email or through the online carrier portal. Finally, set a reminder to "
    "follow up for the policy from the carrier.",
    ["c0366"], WC, "workflow"))

add(make(
    "Which documents typically need a client signature before a workers comp policy can be bound?",
    "Typically the ACORD 130, any supplemental applications, the EFT set-up "
    "form, terrorism rejection forms, and officer exclusion forms where those "
    "apply. Separately, the carrier's quote subjectivities may call for "
    "further items before binding, such as a list of documents requiring "
    "signature, copies of safety manuals, or client contact information for "
    "an inspection.",
    ["c0366"], WC, "form"))

add(make(
    "What is a carrier quote subjectivity?",
    "A subjectivity is something the carrier requires before it will bind "
    "coverage. On a workers compensation quote these can include a list of "
    "documents required for signature, copies of safety manuals, or client "
    "contact information so the carrier can arrange an inspection. Reviewing "
    "and clearing subjectivities is part of the binding process, not "
    "something to leave until after.",
    ["c0366"], WC, "definition"))

# ---------------------------------------------------------------- c0367
add(make(
    "What does policy administration involve after a workers comp policy is bound?",
    "Once coverage is bound and the carrier has all required signed "
    "documentation, the policy is received from the carrier, usually "
    "automatically and emailed within a few business days if not immediately "
    "for workers compensation. You then check the policy thoroughly against "
    "the bound quote or binder, update the agency management system, and send "
    "the policy to the insured electronically once confirmed accurate, "
    "attaching the record of sending to the agency management system.",
    ["c0367"], WC, "workflow"))

add(make(
    "What should I check when reviewing a newly issued workers comp policy against the binder?",
    "Check named insureds, locations, limits, deductibles, classifications "
    "and estimated payrolls, and confirm that any special endorsements such "
    "as waiver of subrogation or officer exclusion forms are actually "
    "included. The review is against the bound quote or binder information, "
    "so discrepancies get caught before the policy goes out to the client.",
    ["c0367"], WC, "workflow"))

add(make(
    "Most carriers download policy data into our system. Do I still need to check the agency management system?",
    "Yes. Most carriers can download policy information directly into the "
    "agency management system, but it is common for not all policy details to "
    "come across, so it is good practice to double check and update the "
    "system accordingly. In some cases you may have to enter the policy "
    "detail manually.",
    ["c0367"], WC, "scenario"))

# ---------------------------------------------------------------- c0368
add(make(
    "Which ACORD form is a workers comp certificate issued on, and what are the easy fields to get wrong?",
    "The certificate is issued on the ACORD 25 form. The fields that commonly "
    "need care are the location address, which is not the mailing address and "
    "should evidence the location coverage applies to, and the insurer "
    "information, which must show the underwriting company rather than the "
    "parent name of the carrier, with the NAIC number matching that "
    "underwriting company.",
    ["c0368"], WC, "form"))

add(make(
    "What is the per statute box on a workers comp certificate for?",
    "Checking the per statute box confirms that the policy meets state laws "
    "and regulations. It sits alongside the limits for Each Accident, Each "
    "Disease and the Policy Limit, and alongside the fields showing whether "
    "owners or officers are excluded, entered as Y for yes or N for no.",
    ["c0368"], WC, "form"))

add(make(
    "How do I evidence a waiver of subrogation on a workers comp certificate?",
    "Show it in the dedicated field with a check mark or a Y, and also write "
    "the waiver of subrogation wording properly in the Description of "
    "Operations box where it applies. The certificate also needs the policy "
    "number, effective and expiration dates, certificate holder name and "
    "address, and the electronic signature of a licensed producer.",
    ["c0368"], WC, "endorsement"))

add(make(
    "What is an endorsement on a workers compensation policy?",
    "An endorsement is a written document issued by the insurance carrier "
    "that modifies or adds specific terms, coverages or conditions to the "
    "original workers compensation policy. It is a legally binding agreement "
    "between the carrier and the policyholder that alters the policy's "
    "provisions.",
    ["c0368"], WC, "endorsement"))

add(make(
    "How do I process an endorsement request from a client, and how long do I wait on the carrier?",
    "Take the client's request for the change, which could be coverages, "
    "adding waivers, changing payrolls, adding locations or other rating "
    "factors, then request the change from the carrier including the "
    "effective date and the specifics. Follow up with the carrier on status "
    "if the endorsement has not been received within 30 days or is not "
    "available on the carrier portal. When it arrives, check it for accuracy, "
    "update the agency management system including coverages and billing, and "
    "send it to the client with an explanation of what changed including "
    "premium, attaching the correspondence to the system.",
    ["c0368"], WC, "workflow"))

# ---------------------------------------------------------------- c0369
add(make(
    "How far ahead should I start a workers comp renewal?",
    "Start proactively around 90 days in advance of the policy expiration. "
    "The renewal process is the set of activities undertaken to review, "
    "evaluate, and either extend or re-market an existing policy for the "
    "client, and starting that early leaves room to gather updated exposures "
    "and market the account if needed.",
    ["c0369"], WC, "numeric"))

add(make(
    "What do I need to gather for a workers comp renewal?",
    "Obtain and evaluate five years of workers compensation loss history "
    "where available, and get an updated experience modification worksheet "
    "from the current carrier underwriter. Then review all primary rating "
    "factors on the expiring policy and get updates from the client, "
    "including business operations, payroll estimates for each "
    "classification, job duties for new staff, locations, and confirmation of "
    "any 1099 workers and their associated payroll. This is also a good "
    "moment to ask whether the client is satisfied with the current carrier "
    "or wants to see other market options.",
    ["c0369"], WC, "workflow"))

add(make(
    "What is a loss control inspection and what happens if my client ignores the recommendations?",
    "A loss control inspection is generally performed by the carrier within "
    "the first 30 to 60 days of the policy and involves an on-site visit to "
    "the insured's premises to assess potential hazards, safety protocols and "
    "risk management practices. The carrier provides recommendations and "
    "guidance in a report, which the insured must acknowledge and address to "
    "stay in good standing. Failure to respond to carrier recommendations can "
    "result in non-renewal or even cancellation of the policy.",
    ["c0369"], WC, "scenario"))

# ---------------------------------------------------------------- c0370
add(make(
    "If the client reports workers comp claims directly to the carrier, what is left for the agent to do?",
    "Proper claims management still falls to the agent even though it is "
    "common practice for the insured to report workers compensation claims to "
    "the carrier directly. That means obtaining regular status updates on "
    "open claims, helping facilitate communication between the carrier's "
    "claims adjuster and the client where necessary, and monitoring progress "
    "to ensure the carrier closes the claim in a timely way.",
    ["c0370"], WC, "workflow"))

add(make(
    "What is a final audit on a workers comp policy and what does it produce?",
    "A final audit is conducted by the carrier at the end of the policy term "
    "to ensure the premium is accurate based on the actual payroll used by "
    "the insured for each classification on the policy. The carrier collects "
    "documentation such as payroll reports, federal or state payroll filings "
    "and descriptions of job duties, and compares them against the original "
    "exposures shown on the policy. If more payroll was used than estimated, "
    "additional premium is due; if less was used, a return premium is sent to "
    "the client.",
    ["c0370"], WC, "definition"))

add(make(
    "My client's payroll came in lower than we estimated at the start of the policy. What happens at audit?",
    "A return premium will be sent to the client. The final audit compares "
    "the actual payroll used for each classification against the original "
    "estimated exposures on the policy, so less payroll than estimated means "
    "money back, and more payroll than estimated means additional premium is "
    "due. Expect the carrier to ask for payroll reports, federal or state "
    "payroll filings and job duty descriptions to support the figures.",
    ["c0370"], WC, "scenario"))

# ---------------------------------------------------------------- c0371
add(make(
    "What are the two methods for looking up a workers comp class code on NCCI?",
    "The Scopes Manual is the more concise and easier method to search for "
    "quick descriptions and codes, while Look Up a Class Code or Rate is "
    "harder to search but provides the full list of all operations and "
    "descriptions included in each code. The recommended approach is to use "
    "the Scopes Manual first to write down a few candidate classifications, "
    "then use Look Up a Class Code to read the full description of everything "
    "each code includes.",
    ["c0371"], WC, "compare"))

add(make(
    "How do I get to the Scopes Index on the NCCI site?",
    "After logging in with your user ID and password, click Access Manuals, "
    "then Underwriting Manuals on the left-hand side, then Scopes Manual from "
    "the drop down menu, and finally Scopes Index from the second drop down "
    "menu. If you do not yet have a login, you request one by going to "
    "www.ncci.com and clicking the email hyperlink under New User to send the "
    "account request form to customer service.",
    ["c0371"], WC, "workflow"))

add(make(
    "What search terms work best when looking up an NCCI class code for a manufacturer?",
    "Type only one word at a time describing the industry or operation. For "
    "broad industries such as manufacturing, construction or contractors, "
    "search by the product or the type of work rather than the industry word "
    "itself. If the client manufactures plastic tubes, type \"Plastic\" "
    "because that is the material they use, which brings up plastic "
    "manufacturing codes; for a food manufacturer type \"Food\"; and for "
    "contractors type the service they provide, such as electrical, plumbing "
    "or carpentry.",
    ["c0371", "c0372"], WC, "workflow"))

# ---------------------------------------------------------------- c0372
add(make(
    "What filters can I use to narrow a Scopes Index search?",
    "You can click Industry to filter and narrow the search, click Operation "
    "Type, for example construction when you are looking for an electrician's "
    "class code, and click State Special to return only codes applicable to "
    "the state of operations. Write down any four-digit codes that look like "
    "a possible match for the business operations, then go back to the NCCI "
    "home page to use the Look Up Class Code section for further research.",
    ["c0372"], WC, "workflow"))

add(make(
    "How should I set the filters in Look Up a Class Code when I already have candidate codes?",
    "Set Code Elements to all elements selected, select the US state or "
    "states you are searching classifications for, set Phraseology Status to "
    "Active, and set Search By to Code Number. You can choose more than one "
    "state but it returns more results, and most codes work for more than one "
    "state anyway.",
    ["c0372"], WC, "workflow"))

add(make(
    "How do the Look Up a Class Code filters differ when I do not have any candidate codes yet?",
    "The What would you like to look up field should always say Class Codes, "
    "Code Elements stays on all elements selected, you still select the state "
    "or states and set Phraseology Status to Active, but Search By changes "
    "from Code Number to either Phraseology Only or Phraseology and Scopes. "
    "Phraseology and Scopes returns more results, though sometimes too many.",
    ["c0372"], WC, "compare"))

# ---------------------------------------------------------------- c0373
add(make(
    "What do I do with the search results in NCCI's class code look up?",
    "Scroll through the results paying attention to the description in the "
    "Phraseology field and the Scopes Description field, and click either "
    "blue link to bring up the class code summary. Then click the Scopes tab "
    "and scroll down to view the details, product descriptions and operations "
    "included within that class code. You may have to try a few different "
    "words, because the search only returns results containing the exact word "
    "you use.",
    ["c0373"], WC, "workflow"))

add(make(
    "I am not certain which class code fits my client's operations. What should I do before quoting?",
    "Read through the Operations, Materials and Services sections thoroughly "
    "looking for the right match. Unless you know the exact operations and "
    "materials used, write down a few classifications you think will fit, "
    "screenshot the Operations, Materials and Services section corresponding "
    "to each, and send them to your agency representative for input and "
    "approval before you quote with the code.",
    ["c0373"], WC, "workflow"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

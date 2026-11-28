import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make

WAVE = "12"
R = []
add = R.append

U = "Umbrella & Excess"
W = "Workers Compensation"

# ---------------------------------------------------------------- c0275
add(make(
    "Client has GL $1,000,000 per occurrence, auto $1,000,000 CSL, employer's liability "
    "$1,000,000, plus a $1,000,000 umbrella with all three scheduled. Cert request wants "
    "$2,000,000 across the board. Are we good?",
    "Yes, the client's current coverage already meets those contract requirements, and you "
    "would be ok to proceed in issuing the certificate as-is. Because all three primary "
    "liability policies are scheduled in the Underlying Schedule of Insurance section of the "
    "umbrella, the $1,000,000 umbrella limit stacks on each of them: general liability "
    "$1,000,000 per occurrence plus $1,000,000 umbrella gives a $2,000,000 per claim limit, "
    "auto liability $1,000,000 combined single limit plus $1,000,000 umbrella gives "
    "$2,000,000, and employer's liability $1,000,000 per claim plus $1,000,000 umbrella gives "
    "$2,000,000. That satisfies the $2,000,000 per claim requirement for all policies.",
    ["c0275"], U, "scenario"))

add(make(
    "How does an umbrella limit combine with an underlying auto policy written on a combined "
    "single limit?",
    "The umbrella limit sits on top of the combined single limit (CSL) rather than replacing "
    "it, so the two add together for the total available per claim. In the training example, "
    "auto liability written at a $1,000,000 CSL with a $1,000,000 umbrella limit produces a "
    "$2,000,000 limit for auto liability. The same stacking logic applies to the general "
    "liability per occurrence limit and the employer's liability per claim limit when those "
    "policies are scheduled on the umbrella.",
    ["c0275"], U, "numeric"))

# ---------------------------------------------------------------- c0276
add(make(
    "The contract wants $3,000,000 GL, $2,000,000 auto and $2,000,000 employer's liability. "
    "My client has $1,000,000 primary on each and a $1,000,000 umbrella. How much umbrella do "
    "I need?",
    "The umbrella would have to be increased to a $2,000,000 limit to meet the contract "
    "requirements. With the current $1,000,000 umbrella stacking on the underlying policies, "
    "the client has $2,000,000 per claim for general liability, $2,000,000 for auto liability "
    "and $2,000,000 for employer's liability, which already satisfies the auto and employer's "
    "liability requirements but falls short of the $3,000,000 general liability requirement. "
    "Raising the umbrella from $1,000,000 to $2,000,000 brings the general liability up to the "
    "$3,000,000 per claim the contract demands.",
    ["c0276"], U, "numeric"))

add(make(
    "If a certificate request shows contract limits higher than what the umbrella currently "
    "provides, what should I do next?",
    "You would need to discuss the need to endorse the current umbrella liability policy with "
    "the agency or the client before making any change, rather than endorsing it yourself. "
    "Note that some agencies have the protocol of issuing the certificate of insurance using "
    "the current available limits first, to see whether the certificate holder will accept or "
    "reject the certificate, before endorsing the policy and incurring additional premium to "
    "the client.",
    ["c0276"], U, "workflow"))

add(make(
    "Is it acceptable to issue a certificate of insurance showing limits lower than the "
    "contract requires?",
    "Some agencies do operate that way as a matter of protocol. Rather than immediately "
    "endorsing the umbrella and charging the client additional premium, they issue the "
    "certificate using the current available limits to see if the certificate holder will "
    "accept or reject it. If the holder rejects it, the conversation about endorsing the "
    "umbrella to the required limit follows. Either way the change is confirmed with the "
    "agency or client first.",
    ["c0276"], U, "form"))

# ---------------------------------------------------------------- c0277
add(make(
    "Client's umbrella lists only the general liability and auto policies on the underlying "
    "schedule, but the cert needs $2,000,000 employer's liability. What's the problem?",
    "The $1,000,000 umbrella limit would not extend to the employer's liability, because only "
    "the general liability and auto liability policies are listed in the Underlying Schedule "
    "of Insurance section of the umbrella. That leaves employer's liability at its $1,000,000 "
    "per claim limit, short of the $2,000,000 required. The umbrella would have to be endorsed "
    "to add the employer's liability policy to the Underlying Schedule of Insurance, and you "
    "would need to confirm that need with the client or the agency first.",
    ["c0277"], U, "scenario"))

add(make(
    "What does the Underlying Schedule of Insurance on an umbrella policy control?",
    "It controls which primary liability policies the umbrella limit actually sits above. A "
    "policy that is scheduled there has the umbrella limit stack on top of it; a policy that "
    "is left off does not get the umbrella limit at all. In the training example, an "
    "employer's liability policy omitted from the schedule stayed at its $1,000,000 per claim "
    "limit while the scheduled general liability and auto policies each picked up the "
    "additional $1,000,000 of umbrella coverage.",
    ["c0277"], U, "definition"))

add(make(
    "What endorsement fixes an umbrella that is missing the employer's liability policy?",
    "The umbrella liability policy is endorsed to add the employer's liability policy to the "
    "Underlying Schedule of Insurance. Once that endorsement is made, the umbrella limit "
    "extends over employer's liability the same way it already does over the scheduled general "
    "liability and auto policies. Confirm the need for the endorsement with the client or the "
    "agency before proceeding.",
    ["c0277"], U, "endorsement"))

# ---------------------------------------------------------------- c0278
add(make(
    "A contract requires $3,000,000 GL, $2,000,000 auto, $2,000,000 employer's liability and a "
    "$5,000,000 umbrella. My client has $1,000,000 primaries and a $1,000,000 umbrella. What "
    "limit do I need?",
    "The umbrella liability policy would have to be increased to a $5,000,000 limit. Even "
    "though the other primary liability policies do not meet the contract requirements with "
    "the existing $1,000,000 umbrella in place, the highest limit required by the contract is "
    "the $5,000,000 umbrella liability limit, so that is what the umbrella itself has to carry. "
    "Once endorsed, the $5,000,000 umbrella limit stacks on top of the other primary liability "
    "limits, which surpasses the contract requirement limits for those coverages as well.",
    ["c0278"], U, "scenario"))

add(make(
    "When a contract names a specific umbrella limit alongside the primary limits, which "
    "figure drives the endorsement?",
    "The highest limit required by the contract drives it, which in these cases is the "
    "umbrella liability limit named in the contract. In the training example the contract "
    "required a $5,000,000 umbrella liability limit, so the umbrella had to be written at "
    "$5,000,000 regardless of the lower $3,000,000 and $2,000,000 figures required for the "
    "underlying coverages. Writing the umbrella at that level then satisfies the underlying "
    "requirements automatically by stacking.",
    ["c0278"], U, "numeric"))

add(make(
    "Do I still need to raise each primary policy if I buy up the umbrella to the contract's "
    "umbrella limit?",
    "No. Once the umbrella is endorsed to the required limit, that limit stacks on top of the "
    "other primary liability limits and surpasses the contract requirement limits for those "
    "coverages. In the example, endorsing the umbrella to $5,000,000 covered the $3,000,000 "
    "general liability, $2,000,000 auto and $2,000,000 employer's liability requirements "
    "without touching the underlying policies, which remained at $1,000,000 each.",
    ["c0278"], U, "compare"))

# ---------------------------------------------------------------- c0279
add(make(
    "How does a claim get reported on an umbrella or excess liability policy?",
    "Claims reporting is typically handled by the agent directly to the carrier after a primary "
    "liability policy limit is exhausted. In cases where a claim would need to be filed under "
    "the umbrella or excess policy, you receive contact from the primary liability claims "
    "adjuster in advance, notifying you of the potential for the claim amount to exceed policy "
    "limits. You then file the claim with the umbrella or excess carrier and provide that "
    "carrier with the contact information for the primary liability claims adjuster. The "
    "insured is likely already aware, but it is good practice to send notice by email to the "
    "insured or agency contact with the update.",
    ["c0279"], U, "workflow"))

add(make(
    "Are umbrella liability policies audited?",
    "Umbrella liability policies are not generally audited after policy expiration. However, if "
    "one of the underlying liability policies is audited, such as workers compensation or "
    "general liability, and one or both result in additional premium, the carrier can issue an "
    "endorsement to the umbrella or excess policy with an increase as well. This is because "
    "umbrella and excess premiums are determined by the exposures and premiums of the "
    "underlying liability policies, so higher audited exposures such as payroll or revenue "
    "raise the umbrella premium too.",
    ["c0279"], U, "definition"))

add(make(
    "Why would an audit on the workers compensation policy change the umbrella premium?",
    "Because the umbrella or excess policy premium is determined by the policy exposures and "
    "premiums for the underlying liability policies. If the workers compensation or general "
    "liability policy is audited with higher exposures such as payroll or revenue, the premium "
    "for that underlying policy increases, which in turn increases the premium for the "
    "umbrella or excess policy. The carrier can issue an endorsement to the umbrella reflecting "
    "that increase.",
    ["c0279"], U, "scenario"))

# ---------------------------------------------------------------- c0280
add(make(
    "Does an audit-driven umbrella premium increase show up right away on a stand-alone "
    "umbrella?",
    "Typically no. The carrier issuing an endorsement to increase the umbrella premium after an "
    "underlying audit will usually only occur where the carrier writing the umbrella or excess "
    "liability coverage also writes the underlying liability coverage. If the umbrella is "
    "written on a stand-alone basis through a separate carrier, it is likely the premium "
    "increase will not be reflected until the updated underlying policy premiums and exposures "
    "are provided at the time of renewal.",
    ["c0280"], U, "compare"))

add(make(
    "What is the practical difference between placing the umbrella with the same carrier as the "
    "underlying policies versus a stand-alone market?",
    "The difference shows up in how quickly audit results flow through to the umbrella premium. "
    "When the same carrier writes both the umbrella or excess coverage and the underlying "
    "liability coverage, it can issue an endorsement increasing the umbrella premium as soon as "
    "the underlying audit produces additional premium. With a stand-alone umbrella through a "
    "separate carrier, the increase is likely to wait until renewal, when the updated "
    "underlying premiums and exposures are provided to that carrier.",
    ["c0280"], U, "compare"))

# ---------------------------------------------------------------- c0281
add(make(
    "What does proper claims management mean in workers compensation?",
    "Proper claims management is the process of efficiently handling and resolving claims filed "
    "by injured workers. It matters because it is how insurance agents provide exceptional "
    "service to their clients. The training approaches it in three parts: understanding the "
    "claims process and lifecycle, the impact of improper claims management, and the practices "
    "that make up proper claims management.",
    ["c0281"], W, "definition"))

# ---------------------------------------------------------------- c0282
add(make(
    "What are the stages in the life cycle of a workers compensation claim?",
    "The claim moves through six stages. The claim is reported to the carrier, then a claim "
    "number and claims adjuster are assigned, then the claim is investigated, then the claim is "
    "accepted or denied, then medical treatment and rehabilitation proceed, and finally the "
    "claim reaches resolution. Understanding each step is what makes proper claims management "
    "possible, because it shows how claims are handled from start to finish.",
    ["c0282"], W, "workflow"))

add(make(
    "Does the agency report workers compensation claims for the client?",
    "Typically not. Insurance agencies do not usually report workers compensation claims on "
    "behalf of their clients, and it is common for the insured to report claims to the carrier "
    "directly. The reason is the significant amount of information required in the reporting "
    "process, such as sensitive employee information, the employee statement, the supervisor "
    "statement and witness statements, which the employer is in a better position to supply.",
    ["c0282"], W, "workflow"))

add(make(
    "What is the FROI and how else can an employer report an injury?",
    "The First Report of Injury form (FROI) is a universal claims reporting form accepted by "
    "all carriers, which can be completed manually and then emailed or faxed to the carrier. "
    "Employers and employees also have the option of reporting online through the carrier "
    "website or by phone. Complete instructions for filing claims with any carrier can always "
    "be found at the very beginning or the end of the policy.",
    ["c0282"], W, "form"))

add(make(
    "How soon after a workers compensation injury is reported does an adjuster get assigned?",
    "A claims adjuster is assigned within 24 to 48 hours of the report of injury being received "
    "by the carrier. The claim number itself is generated automatically right away and serves "
    "as the unique identifier used to organize and track the claim throughout its lifecycle and "
    "for future inquiries. The assigned adjuster then becomes the primary point of contact and "
    "takes charge of managing the claim.",
    ["c0282"], W, "numeric"))

# ---------------------------------------------------------------- c0283
add(make(
    "What is the claims adjuster responsible for on a workers compensation claim?",
    "The claims adjuster guides the insured party through the claims process, answers questions "
    "and addresses concerns. The adjuster is also responsible for analyzing the policy "
    "coverage, applying the relevant laws and regulations, and working toward a fair and timely "
    "resolution of the claim. The adjuster serves as the primary point of contact for the claim "
    "from assignment onward.",
    ["c0283"], W, "definition"))

add(make(
    "Where can I find the claim number and adjuster contact information if the client lost the "
    "notice?",
    "The claim number and claims adjuster information is sent to the client through electronic "
    "notification for future reference, and agents can also locate this information at any time "
    "via the carrier portal. The claim number is generated automatically as soon as the injury "
    "report is received, so it exists even before the adjuster is assigned.",
    ["c0283", "c0282"], W, "workflow"))

add(make(
    "What happens during the claim investigation stage?",
    "Once a claims adjuster is assigned, the adjuster thoroughly examines the circumstances "
    "surrounding the reported injury or illness to ensure a fair and accurate assessment. That "
    "means gathering any missing or additional information beyond what was collected at "
    "reporting, reviewing documentation such as medical records, personnel files, employment "
    "history, job duties, incident reports, safety protocols and training records, and "
    "conducting interviews with the injured employee, employer, witnesses, supervisors and "
    "others who may have useful information. The interviews are recorded to prevent facts from "
    "being changed at a later date.",
    ["c0283"], W, "workflow"))

# ---------------------------------------------------------------- c0284
add(make(
    "Why does the adjuster record interviews during a workers compensation investigation?",
    "Interviews with the injured employee, employer, witnesses, supervisors and other "
    "individuals are recorded to prevent facts from being changed at a later date. The "
    "interviews themselves are used to clarify and validate the details surrounding the "
    "incident, and sit alongside the adjuster's review of documentation and gathering of any "
    "missing information.",
    ["c0284", "c0283"], W, "workflow"))

add(make(
    "What is assessing causation in a workers compensation claim?",
    "Assessing causation is the step where the claims adjuster evaluates the evidence and "
    "information gathered to determine whether the injury or illness is work-related, and "
    "whether any pre-existing conditions may have contributed to the injury. It is the last "
    "part of the investigation stage and feeds directly into the decision to accept or deny the "
    "claim.",
    ["c0284"], W, "definition"))

add(make(
    "How does the adjuster decide whether a workers compensation claim is accepted or denied?",
    "After the investigation is complete, the adjuster reviews all the information and "
    "determines whether the claim will be accepted or denied and how the policy will respond. "
    "That determination involves reviewing the workers compensation policy to assess the scope "
    "of coverage and any applicable exclusions or limitations, evaluating whether the reported "
    "injury or illness falls within the policy's coverage parameters, and considering potential "
    "disputes or complications such as pre-existing conditions and whether the injury is in "
    "fact work-related. Where a dispute arises, the adjuster provides guidance, facilitates "
    "negotiation or mediation if required, and collaborates with legal professionals or claims "
    "supervisors on complex disputes.",
    ["c0284"], W, "workflow"))

# ---------------------------------------------------------------- c0285
add(make(
    "The carrier denied my client's employee's comp claim. Can the employee just use their "
    "health insurance?",
    "If a claim is denied for coverage, the employee may have the option to put treatment "
    "through their personal health insurance, which may help cover the medical costs. What it "
    "will not do is cover missing wages due to time away from work, or the disability benefits "
    "that workers compensation would otherwise have covered. So the gap left by a denial is a "
    "wage and disability gap, not just a medical one.",
    ["c0285"], W, "exclusion"))

add(make(
    "Does medical treatment wait for the coverage decision?",
    "No. The injured employee has likely already sought treatment of some kind with a medical "
    "professional or emergency care facility during the claim process, and any further "
    "treatment recommended by a physician or medical care provider continues on an ongoing "
    "basis throughout the process, even if the determination of coverage has not yet been "
    "completed or is being questioned.",
    ["c0285"], W, "scenario"))

add(make(
    "Which part of the claim cycle is most likely to stall, and why?",
    "The medical treatment and rehabilitation phase carries the highest risk for delays in "
    "processing, which is why monitoring and evaluation during that period is crucial. The "
    "common causes are difficulty communicating between the claims adjuster, medical providers "
    "and injured employee; a lengthy treatment review and approval process for consultations, "
    "surgeries or special therapy; utilization review used to assess the medical necessity and "
    "appropriateness of treatment; claim disputes or litigation; and carrier administrative "
    "bottlenecks such as workload and resource constraints.",
    ["c0285"], W, "definition"))

# ---------------------------------------------------------------- c0286
add(make(
    "What methods do carriers use to push a difficult workers compensation claim to "
    "resolution?",
    "Carriers facilitate return-to-work by encouraging employers to provide light-duty "
    "responsibilities, even while the employee continues to receive medical treatment, which "
    "gets the employee back to work and reduces wage-related costs. They also use negotiations "
    "and settlements to resolve both nuisance claims and litigated claims in order to mitigate "
    "legal expenses. Where the carrier and the medical providers disagree, an independent "
    "medical evaluation by a neutral healthcare professional may be conducted to provide an "
    "objective assessment.",
    ["c0286"], W, "workflow"))

add(make(
    "What is an IME?",
    "An Independent Medical Evaluation (IME) is an assessment by a neutral healthcare "
    "professional, used when there are disagreements between the carrier and the medical "
    "providers on a claim. Its purpose is to provide an objective assessment that the carrier "
    "can rely on during the claim closure and resolution phase.",
    ["c0286"], W, "definition"))

add(make(
    "How long does a workers compensation claim usually stay open?",
    "It varies: claims can be open for as little as a few months up to a few years. The "
    "complete lifecycle depends on the severity of the injury, the required treatments, whether "
    "there are disputes, and whether the claim goes into litigation. Prompt closure is a top "
    "priority for carriers, agents, insureds and employees alike because it minimizes the costs "
    "and payouts associated with prolonged claims.",
    ["c0286"], W, "numeric"))

# ---------------------------------------------------------------- c0287
add(make(
    "What counts as improper claims management?",
    "Improper claims management is the inadequate or ineffective handling of insurance claims "
    "by an insurance agent or carrier. The most common forms are delayed claim processing "
    "caused by lack of communication, documentation, treatment approvals or carrier workload "
    "bottlenecks; lack of communication from the agent to the insured about claim status or "
    "about trends in the frequency or severity of an open claim; and lack of claim advocacy and "
    "monitoring by the agent.",
    ["c0287"], W, "definition"))

add(make(
    "How does mismanaging claims actually hurt the agency rather than just the client?",
    "The problem is twofold. First, inaccuracies and inefficiencies work their way into the "
    "insured's loss runs, which leads to agency clients paying higher premiums. Second, "
    "agencies lose client trust, which in turn leads to loss of business and damage to agency "
    "profitability and reputation. So the client's premium problem becomes the agency's "
    "retention problem.",
    ["c0287"], W, "scenario"))

# ---------------------------------------------------------------- c0288
add(make(
    "What is a reserve on a workers compensation claim?",
    "A reserve is an amount assigned by the claims adjuster when a claim is opened, estimating "
    "the future costs of the claim including medical expenses, lost wages and settlements, and "
    "meant to reflect the expected severity of the claim. Reserves become part of the Total "
    "Incurred amount on a loss run, which is the amount underwriters use to calculate loss "
    "ratios and determine premiums. If reserves are set too high, or are not adjusted in a "
    "timely manner because of mismanagement, they artificially inflate the loss run and can "
    "impact policy premiums.",
    ["c0288"], W, "definition"))

add(make(
    "Why do underwriters react badly to open claims on a loss run?",
    "Open claims listed on a loss run indicate ongoing liabilities and an increased risk of "
    "potential future payouts, so carriers treat their presence as a red flag signifying an "
    "elevated level of risk associated with the policy. As a result, underwriters are likely to "
    "offer higher premiums, provide no additional credits, or even decline coverage altogether "
    "when open claims are present. Mismanagement that prolongs open claims therefore has "
    "significant repercussions on policy premiums.",
    ["c0288"], W, "scenario"))

add(make(
    "Which three factors on a loss run are driven by claims mismanagement?",
    "The three key contributing factors are excessive reserves, open claims, and the Experience "
    "Modification Factor. Each one feeds the premium the policyholder pays: inflated reserves "
    "raise the Total Incurred amount underwriters price from, lingering open claims signal "
    "ongoing liability, and both of those in turn distort the modification factor.",
    ["c0288", "c0289"], W, "definition"))

# ---------------------------------------------------------------- c0289
add(make(
    "How many years of data go into the Experience Modification Factor?",
    "The Experience Modification Factor (EMF) is typically calculated based on the past three "
    "years of data. That is why closing claims out promptly and adjusting them frequently "
    "carries significant value: open claims that remain unresolved, or claims where reserves "
    "were set too high and never properly adjusted, inflate the total incurred losses that feed "
    "the EMF calculation, artificially increasing expected losses and producing a higher "
    "modification factor and higher premium rates for the insured.",
    ["c0289"], W, "numeric"))

add(make(
    "An employee hurt their back, the adjuster set big reserves expecting surgery, but the "
    "employee recovered with therapy. What goes wrong if nobody follows up?",
    "This is the training's worked example. ABC Company's employee injured their back and the "
    "adjuster set initial reserves based on estimated costs for medical treatment and lost "
    "wages, assuming surgery would be required. The employee actually recovered fully after "
    "just 3 months of physical therapy and returned to work full-time, so the actual costs came "
    "in well under the estimate. But the adjuster left the carrier, the claim was never updated "
    "or adjusted in the carrier system, and the agent provided no claims management services or "
    "regular follow-up. By renewal the Total Incurred still reflected the original estimated "
    "reserves, the insured's only coverage option was a policy at significantly higher "
    "premiums, and the agency lost the business.",
    ["c0289"], W, "scenario"))

add(make(
    "Can a claim that cost less than expected still raise my client's premium?",
    "Yes, if the reserve is never corrected. The Total Incurred amount on the loss run is what "
    "underwriters price from, and it includes the reserve, not just the money actually paid. If "
    "the claim is not updated or adjusted in the carrier system, the loss run keeps showing the "
    "original estimated reserves even though the real costs came in far lower, inflating total "
    "incurred losses and the Experience Modification Factor and driving the renewal premium up.",
    ["c0289", "c0288"], W, "scenario"))

# ---------------------------------------------------------------- c0290
add(make(
    "What is proper claims management in a workers compensation context?",
    "Proper claims management is the systematic and efficient handling of workers compensation "
    "claims in a way that ensures fair treatment of the injured employees, maximizes cost "
    "savings for the insurance carrier, and maintains strong relationships with clients. It "
    "offers significant benefits for all parties involved, including the injured employee, the "
    "carrier, the policyholder and the agent.",
    ["c0290"], W, "definition"))

add(make(
    "How does effective claims management benefit the injured employee?",
    "It supports the employee's well-being and financial stability by ensuring they receive "
    "appropriate medical care, disability benefits and compensation for lost wages during "
    "recovery. Early intervention and rehabilitation initiatives are designed to facilitate a "
    "safe and timely return to work, minimizing the duration of absence and promoting "
    "productivity. Prioritizing support and care for injured employees also fosters a positive "
    "employee-employer relationship, which can enhance loyalty, job satisfaction and overall "
    "morale.",
    ["c0290", "c0291"], W, "definition"))

# ---------------------------------------------------------------- c0291
add(make(
    "What does the carrier get out of effective claims handling?",
    "Three things. Accurate assessment and prompt processing help carriers minimize fraudulent "
    "activity by ensuring the legitimacy of claims, preventing unnecessary payouts from "
    "exaggerated or false claims. Carriers also gain cost control: by identifying trends, "
    "patterns and risk factors tied to specific claim types or industries, they can implement "
    "risk management strategies such as workplace safety programs or loss control initiatives "
    "that reduce the frequency and severity of future claims. Finally, timely and accurate "
    "processing creates a positive customer experience that demonstrates the carrier is "
    "delivering on the promises of its policies.",
    ["c0291"], W, "definition"))

add(make(
    "Why should an agent care about managing comp claims instead of leaving it to the carrier?",
    "Because it improves the agent's own outcomes. Monitoring claims lets the agent identify "
    "claim trends and notify clients so they can implement better risk management practices. It "
    "also improves the renewal marketing process: there is nothing worse than pulling a loss run "
    "30-60 days before renewal and being surprised by claim frequency or severity issues the "
    "insured has not been made aware of and that make a significant premium increase likely. "
    "Handling claims efficiently and professionally builds trust, which drives client retention "
    "and referrals and ultimately agency profitability.",
    ["c0291", "c0292"], W, "scenario"))

# ---------------------------------------------------------------- c0292
add(make(
    "What are the benefits of proper claims management to the insured employer?",
    "The insured gains financial stability through coverage of costs for injured employees, and "
    "their employees get appropriate medical treatment, rehabilitation services and "
    "accommodations that facilitate a quicker return to work. That minimizes employee absences, "
    "reducing productivity losses and maintaining business continuity. There is also a positive "
    "impact on insurance premiums, since effective claims management controls costs and "
    "improves the claims experience, and the insured is more likely to be viewed as a favorable "
    "risk by carriers, potentially leading to more competitive premium rates at renewal.",
    ["c0292"], W, "definition"))

add(make(
    "Why do independent agencies struggle to provide claims management services?",
    "The claims process is complex and time-consuming, and independent agencies may lack the "
    "dedicated resources, specialized expertise and streamlined workflows necessary for "
    "efficient claims handling. They also tend to prioritize other aspects of their operations, "
    "such as sales and marketing, which leaves claims management as a secondary concern. This "
    "is the gap third-party companies specializing in claims management are positioned to fill.",
    ["c0292", "c0293"], W, "definition"))

# ---------------------------------------------------------------- c0293
add(make(
    "What are the best-practice steps for providing claims management services?",
    "There are five steps: timely claim reporting, obtaining monthly loss runs, claim "
    "monitoring and follow-up with the adjuster, identifying and notifying the agency of "
    "concerns or issues, and providing the agency with updates. These steps vary depending on "
    "agency preferences or clients, and are tailored and formalized to each agency as they take "
    "advantage of the service.",
    ["c0293"], W, "workflow"))

add(make(
    "If the agency does want us to report the claim, what is the process?",
    "First, receive the complete Injury Report Form 45, which includes detailed information "
    "about the claim such as the employee's name and contact information, the nature of the "
    "injury, the date and location of the incident, and any witness statements. Then promptly "
    "notify the carrier through the designated reporting channel with all relevant details and "
    "supporting documentation. Next, confirm the claim number and claims adjuster contact "
    "information, update it in the agency management system, and provide it to the agency or "
    "client directly depending on agency preference. Finally, establish communication by "
    "contacting the assigned claims adjuster to introduce yourself as the agency's point of "
    "contact.",
    ["c0293", "c0294"], W, "workflow"))

add(make(
    "What document do we need before reporting a claim on the agency's behalf?",
    "The complete Injury Report Form 45. It carries the detailed information about the claim "
    "that the carrier will need, including the employee's name and contact information, the "
    "nature of the injury, the date and location of the incident, and any witness statements. "
    "Without it, the report to the carrier cannot be made with all the relevant details and "
    "supporting documentation.",
    ["c0293"], W, "form"))

# ---------------------------------------------------------------- c0294
add(make(
    "How often should loss runs be pulled for a workers compensation account?",
    "Updated loss runs should be pulled every 30 days, then reviewed, labeled and attached to "
    "the policy header inside the agency management system. Carrier systems provide updates to "
    "claims on a policy usually by the last or first day of each month, and loss runs for "
    "workers compensation can almost always be obtained through the carrier portal.",
    ["c0294"], W, "numeric"))

add(make(
    "What kind of information shows up in the monthly carrier claim updates?",
    "The monthly updates cover new open claims, updates to payments made for medical, legal or "
    "indemnity (lost wages) expenses, increases or decreases to reserve amounts, and claim "
    "closures. For a new open claim the agency management system should be updated with the "
    "claim number, adjuster contact information, date of injury and description of injury, and "
    "a task created for follow-up every 90 days. For a closure, the system should be updated "
    "with the final claim payout amount and the date of closure.",
    ["c0294"], W, "workflow"))

add(make(
    "What should go into the AMS when a new workers compensation claim appears on a loss run?",
    "Enter all the claim information: the claim number, the adjuster's contact information, the "
    "date of injury and the description of injury. Then create a task for follow-up every 90 "
    "days. The updated loss run itself should also be reviewed, labeled and attached to the "
    "policy header inside the agency management system.",
    ["c0294"], W, "workflow"))

# ---------------------------------------------------------------- c0295
add(make(
    "How often should I follow up with the claims adjuster on an open comp claim?",
    "Unless there are special circumstances, updates should be obtained around every 90 days. "
    "The interval reflects the longer expected lifecycle of a workers compensation claim "
    "compared to other lines of coverage. Where the carrier portal offers the ability to review "
    "adjuster notes and claim updates, that should be used whenever possible; otherwise follow "
    "up with the adjuster by email for updates on claim details and progress, including ongoing "
    "medical treatments, investigations, or whether the claim is in litigation.",
    ["c0295"], W, "numeric"))

add(make(
    "Is there anything I can do about a claim with an unusually high reserve?",
    "Yes. When you are getting an update on a claim with a high reserve amount, ask the claims "
    "adjuster the reason the amount was set and whether there is any room for the reserve to be "
    "lowered. Lowering it decreases the Total Incurred amount on the loss run, which in turn "
    "helps with premiums at the time of marketing.",
    ["c0295"], W, "workflow"))

add(make(
    "Why is monitoring and follow-up considered the most important step in claims management?",
    "Because it provides accountability to claims adjusters to stay on top of the claim, and it "
    "gives agencies the details and insight they need for marketing purposes and for consulting "
    "with their clients. Part of doing it properly is documenting all interactions: maintaining "
    "a thorough record of every communication with the claims adjuster, including dates, "
    "discussions and action items, inside the agency management system.",
    ["c0295"], W, "definition"))

add(make(
    "When should the agency be notified about a change to a claim reserve?",
    "A significant increase to a claim reserve or payout should be reported to the agency, with "
    "the guideline being any amount over $10,000, or whatever threshold the agency prefers. "
    "Other concerns that warrant notifying the agency include the claims adjuster being unable "
    "to reach the insured for a response or missing information, the adjuster reporting "
    "difficulty getting the insured to cooperate in bringing the employee back to work on light "
    "duty, and the adjuster advising there is a coverage dispute or that coverage has been "
    "denied.",
    ["c0295", "c0296"], W, "numeric"))

# ---------------------------------------------------------------- c0296
add(make(
    "Which claim trends should we flag to the agency?",
    "Three. Late claims reporting, where claims are not reported promptly, repeat offenders, "
    "where the same employee is injured more than once in the same policy year on a loss run, "
    "and repeat injury types, where three or more claims share the same injury type such as "
    "three back injuries in the same year. Repeat offenders can signal the need for more "
    "effective risk management practices for that position, or fraudulent or exaggerated "
    "claims; repeat injury types usually signal the client needs better risk management "
    "practices.",
    ["c0296"], W, "definition"))

add(make(
    "How quickly should a workers compensation claim be reported?",
    "Claims should be reported same-day or within 24 hours. The reason is that prompt reporting "
    "lets information and statements be gathered while the details are fresh. The agency should "
    "be notified if more than two claims on a loss run show as being reported more than 3 days "
    "after the incident.",
    ["c0296"], W, "numeric"))

add(make(
    "The same employee shows up injured twice in one policy year. What does that mean?",
    "Seeing the same employee injured more than once in the same policy year on a loss run is "
    "treated as a repeat offender trend. It could be a sign that more effective risk management "
    "practices are needed for that position, or it could be a sign of fraudulent or exaggerated "
    "claims. Either way it is one of the trends the agency should be notified about so they can "
    "address it with the client or provide risk management consultation.",
    ["c0296"], W, "scenario"))

add(make(
    "How often do we send claims updates to the agency?",
    "Updates will vary based on agency management system capabilities and preferences, but it "
    "is likely they should be provided on a monthly basis, with the exact method determined "
    "after discussion with the agency and tailored to fit their needs. The updates include any "
    "of the concerns previously identified, significant changes to claim frequency or increases "
    "to reserves, and a high-level overview of account and agency performance as it relates to "
    "claims filed.",
    ["c0296", "c0297"], W, "workflow"))

# ---------------------------------------------------------------- c0298
add(make(
    "Why is a workers compensation policy audited after it expires?",
    "Because the premium was only ever an estimate. Workers compensation premiums are "
    "calculated from factors including the nature of the business, the types of jobs performed "
    "and the employer's payroll, and the policy is initially priced on estimated projections of "
    "annual payroll for each class code based on the job duties the employees perform. The "
    "post-expiration audit verifies the accuracy of that original estimated payroll, which "
    "ensures the carrier receives adequate premium for the true exposure and also helps the "
    "insured in cases of overpayment where payrolls were overestimated.",
    ["c0298"], W, "definition"))

add(make(
    "What is an Estimated Audit endorsement?",
    "An Estimated Audit is an endorsement issued by the carrier to estimate audited payrolls "
    "when the client has not provided the requested audit information. It is normally issued "
    "with anywhere between a 50% to 100% increase to premium due, functioning more as a penalty "
    "fee for non-compliance than as an actual measurement of exposure. A carrier or auditor will "
    "normally make three attempts to obtain the audit information from the client before it "
    "comes to that.",
    ["c0298"], W, "endorsement"))

add(make(
    "How many times will a carrier ask for audit information before taking action?",
    "A carrier or auditor will normally make three attempts to obtain audit information from a "
    "client. If the client still fails to comply, the carrier can generate an Estimated Audit "
    "endorsement estimating the audited payrolls, normally with a 50% to 100% increase to "
    "premium due as a penalty for non-compliance.",
    ["c0298"], W, "numeric"))

# ---------------------------------------------------------------- c0299
add(make(
    "What happens to my client if they ignore the workers compensation audit?",
    "Three things can follow. The carrier generates an Estimated Audit endorsement estimating "
    "the audited payrolls. The carrier can also issue endorsements to the current policy "
    "adjusting the estimated payroll to match the increased payroll from the Estimated Audit "
    "issued for the previous year, though that is only possible if the insured continues "
    "coverage with the same carrier. And it strains the relationship between the insured and "
    "the carrier, including future premium increases or even non-renewal.",
    ["c0299", "c0298"], W, "scenario"))

add(make(
    "What is the consequence of not paying additional premium that comes out of an audit?",
    "Non-payment of any additional premium due as a result of an audit or Estimated Audit can "
    "result in cancellation of the insured's current policy, or the uncollected balance being "
    "sent to collections, which can have damaging effects on the business's credit score. This "
    "is separate from the carrier relationship damage, which can also include future premium "
    "increases or non-renewal.",
    ["c0299"], W, "scenario"))

add(make(
    "What goes wrong when an agency leaves the comp audit entirely to the client and the "
    "carrier?",
    "Many independent agencies fail to monitor or assist with the audit process because they do "
    "not prioritize it or because they delegate it solely to the client, often stemming from "
    "limited resources, time constraints, or a lack of understanding of the complexities of "
    "audits. Without agency involvement, clients risk misclassification of employees, "
    "inaccurate payroll reporting and non-compliance with regulatory requirements, which lead "
    "to higher premiums, penalties for non-compliance, disputes with carriers and even loss of "
    "coverage. Clients perceive this as a lack of support and guidance, leading to "
    "dissatisfaction, loss of trust and in most cases loss of the business to the agency.",
    ["c0299"], W, "scenario"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

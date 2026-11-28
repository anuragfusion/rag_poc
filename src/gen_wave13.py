import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from qa_lib import append, make

WAVE = "13"
LOB = "Workers Compensation"
R = []
add = R.append

# ---------------- c0300 ----------------
add(make(
    "What is the carrier actually trying to confirm when it audits a workers compensation policy?",
    "The audit confirms five key factors: the business operations, the ownership of the business, "
    "the payrolls actually utilized during the policy term, the proper classification of employee "
    "job duties and payroll, and the use of 1099 labor. Within 30-60 days after policy expiration "
    "the insured receives a request from the carrier for documentation that verifies the information "
    "given to the carrier during underwriting when the policy was first bound.",
    ["c0300"], LOB, "definition"))

add(make(
    "What documents do we have to collect from the insured for a workers comp final audit?",
    "You request a payroll report covering the policy term, the Federal 941 quarterly reports, a list "
    "of full names for any 8810 Clerical/Office employees, confirmation of any 1099 labor together with "
    "copies of their certificates of insurance if applicable, and a completed and signed carrier audit "
    "worksheet if applicable. The 941s are federal tax forms employers submit quarterly to the Internal "
    "Revenue Service (IRS) to report income taxes withheld, and they are used to confirm the accuracy of "
    "the payroll report.",
    ["c0300"], LOB, "form"))

add(make(
    "What exactly does the payroll report have to show for an audit?",
    "It must cover the policy term dates rounded to the nearest or previous quarter, and it must show the "
    "full name of each employee, the employee's job title or department, gross (regular) wages, and overtime. "
    "Gross wages include commissions, holiday pay, sick pay and bonuses.",
    ["c0300"], LOB, "form"))

# ---------------- c0301 ----------------
add(make(
    "Our insured is a sole proprietor with no W-2 employees, so there is no payroll report or 941. What do we send?",
    "If there are no W-2 employees there will be no payroll report or Federal 941 reports to produce. In those "
    "cases the carrier accepts individual or business tax returns, Profit & Loss statements, or general ledger "
    "reports, because those show the revenue and proof of expenses such as payroll or subcontracted labor.",
    ["c0300", "c0301"], LOB, "scenario"))

add(make(
    "How many Federal 941 reports do we request for a workers comp audit, and why that number?",
    "Four. Most policy terms run 12 months and the Federal 941 forms are issued on a calendar quarterly basis, "
    "so four 941 reports are needed to cover the four quarters. Which quarters you choose depends on the "
    "expiration date of the policy, rounded either backwards or forwards to match the nearest quarter end or "
    "beginning date.",
    ["c0301"], LOB, "numeric"))

add(make(
    "What are the calendar quarter date ranges used when requesting 941s?",
    "Q1 runs 1/1 to 3/31, Q2 runs 4/1 to 6/30, Q3 runs 7/1 to 9/30, and Q4 runs 10/1 to 12/31. You match the "
    "policy term being audited to these quarters before requesting the payroll report and 941s from the insured.",
    ["c0301"], LOB, "numeric"))

# ---------------- c0302 ----------------
add(make(
    "Policy term is 5/1/2022 to 5/1/2023. Which 941 quarters do I ask for?",
    "You round backwards and request Q2, Q3 and Q4 of 2022 plus Q1 of 2023. The rounding goes backwards because "
    "5/1 is closer to 3/31 than it is to 6/30 in terms of number of days. That is the same set of quarters you "
    "would request for a 4/1/2022 to 4/1/2023 term.",
    ["c0302"], LOB, "scenario"))

add(make(
    "Policy term is 6/1/2022 to 6/1/2023 - which quarters should the 941s cover?",
    "You round forwards and request Q3 and Q4 of 2022 and Q1 and Q2 of 2023, because 6/1 is closest to 6/30. "
    "When you round forward it is possible you will need to wait until that quarter closes, since the form will "
    "not yet be available.",
    ["c0302"], LOB, "scenario"))

add(make(
    "Should the payroll report dates match the policy term exactly or the 941 quarters?",
    "Some carriers and auditors request payroll reports that match the expired policy term exactly, but it is "
    "advisable to round the payroll report dates to the nearest calendar quarter so they match the dates of the "
    "Federal 941s being requested. Whatever dates you chose for the 941s, you request the same time period for "
    "the payroll report, and they should match exactly. This rounding gives better ability to confirm the "
    "accuracy of the payroll data provided to both FBSPL and the auditor.",
    ["c0302"], LOB, "workflow"))

# ---------------- c0303 ----------------
add(make(
    "For a 6/1/2022 to 6/1/2023 policy, what payroll report dates do I request?",
    "You round forwards and request payroll dates from 7/1/2022 to 6/30/2023, because 6/1 is closest to 6/30. "
    "As with the 941s, rounding forward may mean waiting until that quarter closes before the payroll report is "
    "available. By comparison, a 4/1/2022 to 4/1/2023 term would call for payroll dates of 4/1/2022 to 3/31/2023.",
    ["c0303"], LOB, "scenario"))

add(make(
    "What goes in the subject line and body of the audit information request email to the client?",
    "The subject line follows the pattern of the policy years, the line of business, 'Audit Information Request' "
    "and the client name. The body tells the insured which carrier's workers compensation policy expired and on "
    "what date, says the payroll during the policy term must now be audited, offers to process the audit with the "
    "carrier on their behalf, and then lists the quarterly 941 forms and the payroll report dates needed. The "
    "agency contact is copied, and the template is kept in SweetProcess with adjustments made as needed before "
    "sending.",
    ["c0303"], LOB, "form"))

add(make(
    "Why do we ask the client to break out job titles and departments on the payroll report?",
    "Because the employee job titles or departments are critical to ensure proper employee classification and "
    "rating. The request also asks for employee full names, a list of employee names who perform strictly office, "
    "clerical or executive duties, and gross wages with overtime broken out separately if applicable.",
    ["c0303"], LOB, "workflow"))

# ---------------- c0304 ----------------
add(make(
    "What happens if the insured can't produce certificates of insurance for their 1099 contractors?",
    "Failure to provide the certificates will result in the 1099 payroll being included as part of the insured's "
    "total audited payroll. The request asks for payroll reports for any 1099 contracted labor along with those "
    "contractors' certificates of insurance showing evidence of workers compensation in force during the time the "
    "work was performed.",
    ["c0304"], LOB, "scenario"))

add(make(
    "What do we tell the client happens if they ignore the audit request?",
    "If the request for audit information is not complied with, the carrier will issue an Estimated Audit with an "
    "automatic increase to the premium due of 50% or more. The template warns the client about this to avoid that "
    "outcome and any other disruption to their billing, and asks them to send the requested information by a date "
    "entered as seven days later.",
    ["c0304"], LOB, "numeric"))

add(make(
    "The documents just came back from the insured - what do I check before I start processing?",
    "Go back to your original request and confirm that the payroll report dates reflect the time frame requested, "
    "that the payroll report shows employee full name, position titles, gross wages and overtime broken out "
    "separately, that the Federal 941 reports reflect the time frame requested, and that the insured provided a "
    "list of names for all clerical employees. Where applicable, also confirm the carrier audit worksheet was "
    "completed properly and signed by the insured, and that you have the 1099 subcontracted labor payroll report "
    "with a corresponding workers compensation certificate for each. A Profit & Loss, General Ledger or tax return "
    "stands in where no payroll report exists.",
    ["c0304"], LOB, "workflow"))

# ---------------- c0305 ----------------
add(make(
    "What do I need on hand before preparing a workers comp audit for the carrier?",
    "You need all the audit documentation previously obtained from the insured, a copy of the expired workers "
    "compensation policy, and a copy of the previous year's final audit worksheet or final audit if one is "
    "available. Before sending anything to the carrier you must check the audit data to identify potential "
    "discrepancies and address any incomplete or inaccurate information, and how you do that depends on the "
    "method you are using to process the audit.",
    ["c0305"], LOB, "workflow"))

add(make(
    "What information do I pull off the expired workers compensation policy itself?",
    "Pull the named insured, the policy term, the class codes, the estimated payrolls for each class code, the "
    "Classification Schedule Breakdown or policy rating page, and the Officer Exclusion Endorsement if one "
    "applies.",
    ["c0305"], LOB, "workflow"))

add(make(
    "Why do I need to look at mid-term endorsements before pulling policy data for an audit?",
    "Because you need the most updated and accurate information. Endorsements issued throughout the year can "
    "change what you would otherwise read off the original policy - it is common for policies to be endorsed to "
    "adjust payrolls after the previous year's audit, or for correction endorsements to be issued after an initial "
    "policy check.",
    ["c0305"], LOB, "endorsement"))

# ---------------- c0306 ----------------
add(make(
    "Why isn't it enough to know whether the owners are excluded on a workers comp policy?",
    "Because complete ownership information for the business is asked on every method of processing the audit, not "
    "just the exclusion status. You review the policy for the Officer/Owner Exclusion endorsement and note the names "
    "to be excluded, then review the agency management system for ownership information, which could appear on a "
    "prior audit, a submission, or an ACORD 130. Note any names listed as part of ownership but not listed on the "
    "exclusion endorsement, since it is possible not all owners are excluded from coverage.",
    ["c0305", "c0306"], LOB, "workflow"))

add(make(
    "I can't find ownership information anywhere in the agency management system. What now?",
    "Ask the agency contact for clarification, and confirm the owner's role and duties in the operations of the "
    "business so that person can be properly classified.",
    ["c0306"], LOB, "scenario"))

add(make(
    "How is overtime handled when calculating audited payroll?",
    "Overtime has to be broken out separately from gross payroll, because most overtime is paid as time and a half "
    "and carriers will only charge for the regular hourly compensation at time of audit. To calculate the amount of "
    "overtime to remove from the gross payroll, carriers take the total overtime amount and multiply it by .3333, "
    "or one third. The result is called the Net Audited payroll.",
    ["c0306"], LOB, "numeric"))

add(make(
    "Which payroll report categories do carriers leave out of the audit calculation?",
    "Carriers do not include employer contributions for 401k or retirement plans, health insurance premiums "
    "(sometimes called a cafeteria plan), reimbursements for business expenses, housing allowances or tuition "
    "assistance, or severance pay. The categories shown on a payroll report will vary, so you have to read the "
    "report carefully to spot them.",
    ["c0306"], LOB, "exclusion"))

# ---------------- c0307 ----------------
add(make(
    "Where on the Federal 941 do I find the wage figure for the audit?",
    "Locate the value in field 5a for Total wages for each quarter requested. The estimated audit summary sheet "
    "totals all four quarters, and in a perfect world that combined total will match the Gross Payroll amount.",
    ["c0306", "c0307"], LOB, "form"))

add(make(
    "The gross payroll on the report is higher than the sum of the four 941s. Is something wrong?",
    "No, that is acceptable. Federal 941 amounts do not account for cafeteria plans or benefits the employer "
    "provides, because those are not subject to social security or medicare taxes. So if gross wages on the payroll "
    "report exceed the combined 941 total, it is likely there are health benefit plans or some other non-taxable "
    "reimbursement in the payroll report. The reverse is the problem: if the total of the Federal 941 reports is "
    "higher than the payroll, you are missing payroll.",
    ["c0307"], LOB, "scenario"))

add(make(
    "What are the ways a carrier will have an audit completed?",
    "There are three common methods, and which one is used varies by carrier and by the size and complexity of the "
    "account. The carrier may have a carrier audit worksheet completed and emailed to its premium audit department, "
    "may have the audit completed electronically online through a carrier platform, or may hire a third party "
    "auditing company to handle it electronically or by an onsite visit to the insured's location. These requests "
    "are typically sent out within 30 days of policy expiration, though you can begin gathering information from "
    "the insured in advance.",
    ["c0307"], LOB, "compare"))

# ---------------- c0308 ----------------
add(make(
    "What is Method One for processing a workers comp audit?",
    "Method One is completion of the carrier audit worksheet. It is the easiest method and is commonly used by "
    "carriers for small to mid-size accounts. The worksheet is a four-page document containing simple questions, "
    "and the carrier attaches and mails it to the insured for completion, signature, and return to the carrier "
    "along with the required documentation. Insureds often disregard these requests because they feel overwhelmed "
    "by the process and documents, or assume no response is necessary without direct advice from their agent.",
    ["c0307", "c0308"], LOB, "definition"))

add(make(
    "Walk me through how FBSPL handles the carrier worksheet method.",
    "First, be proactive and contact the carrier's premium audit department within 30 days of policy expiration to "
    "request an emailed copy of the worksheet. Second, send the worksheet to the client for completion and "
    "signature, along with the request for the audit documentation that has to go back to the carrier. Third, "
    "review the documentation for accuracy and email the completed and signed worksheet to the carrier premium "
    "audit department with the required documentation for processing. This should be the preferred FBSPL method "
    "for processing audits for agency clients.",
    ["c0308"], LOB, "workflow"))

add(make(
    "What do I check on each question of the completed carrier audit worksheet?",
    "Question 1, is the description of business operations accurate. Question 2, are all owners listed, and if an "
    "Officer Exclusion endorsement exists on the policy the names should match. Question 3, are employees listed, "
    "though they do not need to be listed separately if a payroll report with gross wages and title or department "
    "was provided. Question 4, is the 1099 labor box checked Yes or No, and if Yes, are those workers listed on the "
    "form or on a separate payroll report and are their certificates of insurance present. Question 5, do you have "
    "the payroll report and 941s. Question 6, is the worksheet signed.",
    ["c0308"], LOB, "form"))

# ---------------- c0309 ----------------
add(make(
    "Besides the worksheet questions, what else do I confirm before emailing a Method One audit to the carrier?",
    "Confirm that the total gross wages on the payroll report are higher than or equal to the total of the Federal "
    "941s, that the payroll report clearly provides employee job titles or departments for proper classification, "
    "and that you have a list of 8810 employees from the insured. If you do not have that list, review the payroll "
    "report, build the list based on title or department, and send it to the insured for approval. Once those are "
    "confirmed you can email the audit and documentation to the carrier premium audit department with a copy to the "
    "agency contact, using the email template in SweetProcess.",
    ["c0309"], LOB, "workflow"))

add(make(
    "What is Method Two and how does the client get into it?",
    "Method Two is completion of the audit online, and it is becoming more common for small to mid-size accounts. "
    "The carrier sends the client an audit request letter or email containing a registration link to the carrier's "
    "audit portal. Once registered, the client can answer the audit questions online and upload the required audit "
    "documentation directly on the portal.",
    ["c0309"], LOB, "definition"))

add(make(
    "The carrier wants our client to do the audit on their online portal. How can we help?",
    "There are two options. First, contact the carrier premium audit department and ask whether a carrier worksheet "
    "is available instead of online processing - if yes, you follow Method One. Second, have the client register on "
    "the carrier portal and provide the required audit documentation and their log-in credentials to FBSPL, so FBSPL "
    "can answer all the audit questions and submit the documentation through the portal. The questions are generally "
    "the same as the carrier worksheet, but carrier platforms can vary.",
    ["c0309"], LOB, "scenario"))

# ---------------- c0310 ----------------
add(make(
    "If the audit has to be done online, what answers do I need ready before I log in?",
    "You need the description of business operations, a complete list of owners along with the Officer Exclusion "
    "endorsement if it applies, and confirmation of any 1099 labor including a payroll report for them and their "
    "certificates of insurance. You also need a payroll report that clearly provides employee job titles or "
    "departments for proper classification, a list of 8810 employees from the insured, and confirmation that the "
    "total gross wages on the payroll report are higher than or equal to the total of the Federal 941s. The "
    "preference is still to obtain a carrier worksheet from the premium audit department and follow Method One.",
    ["c0310"], LOB, "workflow"))

add(make(
    "When does a carrier use a third party auditor instead of a worksheet?",
    "Method Three is used by carriers for mid-size to larger accounts, or for more complex industries that may "
    "require more information than a carrier audit worksheet shows. For those accounts carriers contract with "
    "outside third party auditors, who are generally former licensed agents, underwriters, or people with prior "
    "experience working for state insurance departments or actuaries.",
    ["c0310"], LOB, "compare"))

add(make(
    "How will I know a third party auditor has been assigned to my client's audit?",
    "You will know either because the agency forwards you an email or voicemail from the auditor asking for "
    "assistance, or because the carrier tells you a third party auditor has been assigned when you call to ask for "
    "the audit worksheet within 30 days of policy expiration.",
    ["c0310"], LOB, "workflow"))

# ---------------- c0311 ----------------
add(make(
    "What does the third party auditor normally want to do, and how does FBSPL redirect that?",
    "The normal process is that the third party auditor calls the insured to schedule an onsite appointment at the "
    "insured's location to review the required documentation and complete the audit, and if the auditor has "
    "difficulty reaching the client he or she contacts the agent for assistance. This is not the preferred method. "
    "FBSPL instead contacts the auditor to advise that it represents the insured as the authorized agent, that "
    "payroll records are not kept onsite, and that it is working with the client to obtain the necessary audit "
    "information to send electronically, then obtains the documentation, creates the WC Audit Summary sheet, and "
    "emails that sheet with all required documentation to the auditor.",
    ["c0310", "c0311"], LOB, "workflow"))

add(make(
    "Which fields on the WC Audit Summary worksheet am I allowed to edit?",
    "Only the fields highlighted in yellow. The data you see on the Summary Report and Calculation sheets is for "
    "example purposes and should be updated or deleted before you continue, but do not delete or override data from "
    "non-highlighted fields because those contain formulas.",
    ["c0311"], LOB, "workflow"))

add(make(
    "What is the first thing to enter on the WC Audit Summary sheet?",
    "Enter the class codes from the policy onto the summary sheet as your first step, then familiarize yourself with "
    "those class codes so you understand the nature of the business operations and what each classification "
    "includes. That tells you how many different employee classifications to look out for on the payroll report and "
    "how to classify the employees properly. If an Officer Exclusion endorsement is present, enter the full names of "
    "the owners or officers listed on it; if no endorsement exists, leave those fields blank.",
    ["c0311"], LOB, "workflow"))

# ---------------- c0312 ----------------
add(make(
    "When I fill in the 941 section of the summary, what do I have to watch out for?",
    "List the gross wages from the 5a section of the forms in each applicable quarter, and make sure to update the "
    "year for that quarter, since it is likely the quarters will be split between multiple years.",
    ["c0311", "c0312"], LOB, "workflow"))

add(make(
    "Do I have to list every single employee on the WC Audit Summary for a large company?",
    "No. For a large company it is not necessary to list every employee as shown in the example. The only employee "
    "names carriers require to be broken out, along with job title and/or listed duties, are the 8810 employees. "
    "Auditors want to verify those employees are properly classified in that category because 8810 is the lowest "
    "rated class code.",
    ["c0312"], LOB, "numeric"))

add(make(
    "The payroll report shows an overtime column - how do I know whether to break it out?",
    "You have to determine whether the overtime is already part of the total Gross Wages or Regular Wages, or "
    "whether it is truly separate. If the overtime amount is included in the total for gross wages, you must break "
    "out the two amounts on the worksheet so the calculations come out right. If the payroll report is in PDF and "
    "you have Adobe Acrobat Pro or similar software, converting it to Excel makes the information easier to extract.",
    ["c0312"], LOB, "workflow"))

add(make(
    "We still don't have COIs for the insured's 1099 contractors after asking once. What do we do?",
    "Double check a second time with the insured to see whether the certificates can be obtained. If they cannot, "
    "the 1099 payroll will need to be included and added to the gross payroll and properly classified based on the "
    "work performed. In most cases the 1099 payroll is on a separate report, so be careful not to overlook it.",
    ["c0312"], LOB, "scenario"))

# ---------------- c0313 ----------------
add(make(
    "An owner is included for coverage but doesn't appear on the payroll report. What payroll goes on the audit?",
    "The Minimum Owner Payroll is applied, according to the state minimum requirement and the year the policy was "
    "first effective. You look up the Minimum Owner Payroll for that specific state and year, using the year of the "
    "original effective date of the policy, and then add that amount to the final payroll calculations for that "
    "owner on the audit worksheet or at the bottom of the summary.",
    ["c0313"], LOB, "workflow"))

add(make(
    "Does the minimum owner payroll rule apply to a silent partner who doesn't work in the business?",
    "No. The minimum owner payroll rule does not apply to owners who are not part of the daily operations of the "
    "business, such as silent partners or investors. If they are legally owners but not part of daily business "
    "operations, you do not need to include them for payroll purposes, but you do show that they are a silent "
    "partner.",
    ["c0313"], LOB, "exclusion"))

add(make(
    "An included officer's payroll on the report is above the state maximum - how is that handled mechanically?",
    "You look up the Maximum Owner Payroll for that state and for the year of the original effective date of the "
    "policy. Then you subtract the maximum owner payroll from the owner payroll shown on the report, and deduct the "
    "difference from the gross payroll. The deduction is taken from the class code the officer belongs to - for "
    "example, a President of the company performs a position within an office, so he is classified under 8810 and "
    "the difference comes off the 8810 gross payroll.",
    ["c0313", "c0314"], LOB, "workflow"))

# ---------------- c0314 ----------------
add(make(
    "What is on the second tab of the Work Comp audit summary?",
    "The second tab holds an accuracy checklist you review to make sure you have included everything necessary on "
    "the summary before sending it to the auditor. Each question has a drop-down field where you select Yes, No or "
    "NA, and you answer all of them.",
    ["c0314"], LOB, "definition"))

add(make(
    "Do I have to answer every question on the accuracy checklist myself?",
    "No. The last four questions are answered automatically based on the data you input on the summary spreadsheet, "
    "and they serve as a check and balance for accuracy, so they do not need to be manually answered. If all four of "
    "those fields show 'True', your spreadsheet has been completed accurately.",
    ["c0314"], LOB, "workflow"))

add(make(
    "What does the third tab of the Audit Summary do?",
    "The third tab provides an estimated Additional or Return Premium for the audit once you send it to the carrier. "
    "You fill out only the fields highlighted in yellow and leave the formulated fields alone. Refer to the expired "
    "workers compensation policy for the Schedule of Classification Rating factors, and populate the expired "
    "payrolls, the rates for each classification, and the remaining rating factors.",
    ["c0314"], LOB, "definition"))

add(make(
    "How do I enter the Expense Constant and Waiver of Subrogation on the estimated audit tab?",
    "Those two are flat fees rather than rates, so you type in the dollar amount associated with each instead of "
    "entering a rate.",
    ["c0314"], LOB, "numeric"))

# ---------------- c0315 ----------------
add(make(
    "How do I know I entered the expiring policy data into the estimate sheet correctly?",
    "After entering the expired payrolls, rates and rating factors from the workers compensation policy, check the "
    "total premium at the bottom of the first row. It should match the premium shown on the workers compensation "
    "policy. Do not worry if it is a few dollars off, since that can be due to rounding errors. In the training "
    "example the expiring premium is $8,748 on the policy, which matches the Total Original Policy premium shown on "
    "the worksheet.",
    ["c0315"], LOB, "workflow"))

add(make(
    "Where do I read the estimated audit result, and what does a payroll increase tell me?",
    "The estimated audit results appear in the middle column of the comparison sheet. In the training example the "
    "original estimated payrolls totaled $572,000 but the actual payroll data from the client showed net payrolls of "
    "$715,640, an increase in payroll of around 25%. Because payroll increased, you can expect the premium to "
    "increase as well, and the estimated additional or return premium is shown in that middle column.",
    ["c0315"], LOB, "scenario"))

add(make(
    "Walk me through the additional premium calculation in the training example.",
    "On net payrolls of $715,640 the sheet shows the policy premium would be $10,783. The original policy premium "
    "was $8,748, so if the carrier agrees with the calculations and processes the audit as estimated, there would be "
    "an approximate additional premium due of $2,035. In that example the client had also made an accidental "
    "overpayment of $1,024, which was entered manually and subtracted at the bottom of the sheet, adjusting the "
    "expected additional premium due from $2,035 to $1,011.",
    ["c0315"], LOB, "numeric"))

# ---------------- c0316 ----------------
add(make(
    "Where do I enter a credit or extra payment on the estimated audit sheet?",
    "At the bottom of the sheet, in the manual adjustment field - that is where the accidental overpayment of "
    "$1,024 was entered and subtracted in the training example. Adding additional payments or credits will not be "
    "typical, but if you do need a manual adjustment, that field is the appropriate place for the input.",
    ["c0316"], LOB, "workflow"))

add(make(
    "What exactly do I send the third party auditor, and what do I keep back?",
    "Create a PDF of the first page of the Audit Summary Worksheet showing the payroll data and send that, along "
    "with the payroll report, the Federal 941s, and the 1099 payroll report and certificates of insurance if "
    "applicable. Do not send the entire Excel spreadsheet or the Estimated Audit Comparison calculation sheet - "
    "those are for your records only. Use the Email Template for sending audit information to a carrier in "
    "SweetProcess.",
    ["c0316"], LOB, "form"))

add(make(
    "Should I explain to the auditor why my payroll dates don't match the policy term?",
    "Yes. The sample email to the auditor states plainly that while the policy term was from 5/1/2022 to 5/1/2023, "
    "the payroll records obtained are from 4/1/2022 to 3/31/2023 in order to correspond with the Federal 941s, and "
    "then invites the auditor to advise if further information is needed. The email goes to the carrier premium "
    "audit department or auditor with the agency contact copied, and the subject line carries the client name, "
    "'Audit Data', the line of business, the policy number and the policy term.",
    ["c0316"], LOB, "form"))

# ---------------- c0317 ----------------
add(make(
    "How do I use the Estimated Audit Comparison tab once the carrier's final audit arrives?",
    "Pull up the Estimated Audit Comparison tab and enter the carrier's final audited payrolls in the upper "
    "left-hand corner. That populates the calculations for the Final Audit premium in the third column, and those "
    "calculations should match the carrier audit.",
    ["c0317"], LOB, "workflow"))

add(make(
    "The carrier changed a rating factor on the final audit. Where do I reflect that?",
    "Make the adjustment on the right-hand-side column of the Estimated Audit spreadsheet so it matches the carrier "
    "audit. The policy rating factors should otherwise be the same as originally entered.",
    ["c0317"], LOB, "workflow"))

# ---------------- c0318 ----------------
add(make(
    "How close does my estimate have to be to the carrier's final audit before I accept it?",
    "As long as you are within $1,000 of the estimated audit, you can consider the audit to be processed accurately. "
    "In the training example the estimated final audited payrolls were $715,640 against actual audited payrolls of "
    "$715,634, and the estimated additional premium due of $1,011 came back from the carrier as $1,001. The numbers "
    "may not match exactly and that is expected.",
    ["c0318"], LOB, "numeric"))

add(make(
    "The final audit checks out. What are the closing steps?",
    "Finish processing the audit within the agency management system, which includes creating the audit transaction, "
    "updating the ACORD 130 with the final audited payrolls, and completing any billing transactions. Then send the "
    "final audit to the client with a copy to the agency contact using the Email Template for Final Audit to Client "
    "in SweetProcess. That email attaches the final audit, states whether it generated additional or return premium "
    "and the amount, notes it will reflect on the next billing statement, and directs questions to the agency contact.",
    ["c0318"], LOB, "workflow"))

add(make(
    "When does a final audit become a dispute rather than something we just process?",
    "When the carrier's final audit does not match the data originally sent to the carrier, or when there are large "
    "discrepancies between the estimated audit premiums you calculated and what the carrier calculated. In those "
    "cases you need to dispute the audit with the carrier or auditor rather than processing it.",
    ["c0318"], LOB, "scenario"))

# ---------------- c0319 ----------------
add(make(
    "What is an audit dispute?",
    "An audit dispute is a discrepancy between the final audit processed by the carrier and the information sent in "
    "by the agent or the insured. You file a formal dispute to request corrections to the audit, or to get the audit "
    "formally processed in the case of an Estimated Audit.",
    ["c0318", "c0319"], LOB, "definition"))

add(make(
    "What are the quick signs that an audit needs to be disputed?",
    "Three things. The audited payroll is higher than the payroll originally sent in; there is an unexpected "
    "additional premium or the premiums are not matching on the Estimated Audit Premium sheet; or an Estimated Audit "
    "was issued by the carrier because the insured never supplied the audit information.",
    ["c0319"], LOB, "workflow"))

add(make(
    "Why do audit results come back wrong most often?",
    "The most common cause is misclassification of employees, meaning an employee is assigned to a class code that "
    "does not accurately reflect their duties - this can be done by the insured or the auditor, and it is quite "
    "common for auditors to reclassify employees if they feel the employee performs duties outside the original "
    "scope. An auditor may move an employee out of 8810 Clerical into a higher rated class code because of one "
    "specific job function, or the agent may never have discussed classifications with the client and simply quoted "
    "off the expiring policy or lumped all employees into one classification. The other common causes are "
    "overlooking Owner/Officer exclusions or not applying officer minimum and maximum payroll amounts, failing to "
    "provide certificates of insurance for 1099 contractors or to include their payroll, and missing payroll or "
    "inaccurate payroll report dates.",
    ["c0319"], LOB, "compare"))

# ---------------- c0320 ----------------
add(make(
    "What is the very first step in disputing a workers comp audit, and why does it matter?",
    "Call the carrier billing or premium department to advise that you will be disputing the audit. This matters "
    "because it causes any additional premium generated by the audit to be suspended, so it is not charged or "
    "automatically deducted from the insured's account on the next billing date.",
    ["c0319", "c0320"], LOB, "workflow"))

add(make(
    "The carrier charged my client for their 1099 contractors' payroll. What do I send to fix it?",
    "Identify the reason for the discrepancy and send the documentation that corrects it - here, certificates of "
    "insurance showing evidence of workers compensation coverage for the 1099 contractor covering the dates when the "
    "work was performed. By the same logic, if payroll was improperly classified you provide an email from the "
    "insured confirming the employee's duties, if the carrier did not exclude Officer/Owner payroll you provide a "
    "copy of the endorsement from the policy, and if an Estimated Audit was received you provide the audit data from "
    "the insured for the carrier to process.",
    ["c0320"], LOB, "scenario"))

add(make(
    "What goes into the dispute email to the carrier?",
    "Email the carrier premium audit department, copying the agency contact, with a subject line carrying the client "
    "name, the line of business, 'Final Audit Dispute' and the policy number. Attach a copy of the audit you are "
    "disputing and include a thorough description of exactly what you are requesting to be revised, along with all "
    "supporting documentation.",
    ["c0320"], LOB, "form"))

# ---------------- c0321 ----------------
add(make(
    "Which attachments does the sample audit dispute email list?",
    "A copy of the audit issued, a corrected payroll report, certificates of insurance for 1099 labor, a copy of the "
    "Officer Exclusion endorsement, and an email confirmation of duties from the insured for any employee needing "
    "reclassification. The email then asks for prompt attention to correct the audit and offers to supply any "
    "additional information needed.",
    ["c0320", "c0321"], LOB, "form"))

add(make(
    "The carrier sent back a revised audit after our dispute. What's left to do?",
    "Process the revised audit in the agency management system as usual and send a copy of the audit to the client "
    "for their records. At that point the audit process is considered completed.",
    ["c0321"], LOB, "workflow"))

# ---------------- c0322 ----------------
add(make(
    "What is workers compensation coverage?",
    "Workers compensation coverage is a type of insurance that provides benefits to employees who suffer "
    "work-related injuries or illnesses. It is a crucial component of risk management for businesses because it "
    "helps protect both employees and employers in case of unforeseen accidents or occupational diseases that occur "
    "during the course of employment.",
    ["c0322"], LOB, "definition"))

add(make(
    "What topics does the Workers Compensation Part 1 course cover?",
    "Part 1, Coverage Fundamentals, builds a foundation for defining workers compensation, understanding its "
    "purpose and the coverage offered, and how premiums are determined. It is broken into sections on definition "
    "and legal requirements, policy structure, coverage, special endorsements and policy wording, the rate "
    "determination process, and premium rating factors.",
    ["c0322"], LOB, "definition"))

# ---------------- c0323 ----------------
add(make(
    "What is the purpose of workers compensation coverage for the employee versus the employer?",
    "The purpose is twofold. For employees, workers compensation ensures they receive prompt and appropriate medical "
    "treatment, wage replacement, and rehabilitation services in the event of a work-related injury or illness. For "
    "employers, it protects business assets from costly lawsuits or regulatory penalties resulting from workplace "
    "injuries or illnesses, and by transferring the risk of employee injuries to the insurance provider, employers "
    "can manage their financial resources more effectively and avoid significant out-of-pocket expenses.",
    ["c0323"], LOB, "compare"))

add(make(
    "Beyond paying claims, what else does carrying workers comp do for an employer?",
    "It demonstrates a commitment to the employees' well-being and helps promote a safer work environment by "
    "incentivizing employers to implement proper safety measures and risk management practices.",
    ["c0323"], LOB, "definition"))

add(make(
    "A factory worker slipped on an oily patch walking to his workstation and hurt his back. Is that covered?",
    "Yes. Workers compensation coverage would pay his medical expenses and provide temporary disability benefits "
    "while he is unable to work. In the training scenario, Bob operates heavy machinery in a factory, slips and "
    "falls on an oily patch on the floor on his way to his workstation, injures his back, and cannot work for "
    "several weeks.",
    ["c0323"], LOB, "scenario"))

# ---------------- c0324 ----------------
add(make(
    "Our data entry clerk developed carpal tunnel from years of typing. Does workers comp pick that up?",
    "Yes. In the training scenario Mary is a data entry clerk who spends most of her day typing, develops pain in "
    "her wrists and hands from the repetitive motion, and is diagnosed with carpal tunnel syndrome requiring "
    "surgery and physical therapy. Workers compensation covers her medical expenses and provides temporary "
    "disability benefits while she is unable to work.",
    ["c0324"], LOB, "scenario"))

add(make(
    "An employee was assaulted during an armed robbery at our retail store. What does workers comp pay for?",
    "In the training scenario Tom works in a retail store, is robbed at gunpoint by a customer, and is physically "
    "assaulted, suffering head and back injuries. He files a workers compensation claim with his employer's "
    "insurance company, which covers his medical expenses and provides temporary disability benefits while he is "
    "unable to work. He also receives counseling to help him cope with the psychological trauma of the incident.",
    ["c0324"], LOB, "scenario"))

add(make(
    "Does a business have to carry workers comp if its employees are only part-time?",
    "In most jurisdictions employers are required by law to provide workers compensation insurance if they have any "
    "W-2 employees, no matter whether those employees are part-time or full-time. Specific laws and regulations "
    "vary by country and state, so check the legal requirements on the appropriate regulatory website, the "
    "Department of Insurance, for each jurisdiction. States carry their own fines and penalties for failing to "
    "carry coverage, but the underlying objective is to ensure employees are protected and their rights upheld.",
    ["c0324"], LOB, "scenario"))

if __name__ == "__main__":
    out = pathlib.Path(f"/home/claude/work/data/waves/wave_{WAVE}.jsonl")
    n = append(R, out)
    print(f"wave{WAVE}: wrote {n}/{len(R)} records -> {out}")

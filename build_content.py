"""Editable study content. Run with Python to regenerate bank.js and JSON exports."""
import json, csv
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / 'data'
OUT.mkdir(exist_ok=True)
SOURCES = {
 'outline': {'title':'Texas All Lines Adjuster exam outline (not distributed)', 'url':'', 'note':'The exam outline informed topic scope, but the third-party source file is intentionally excluded from this repository. Verify current requirements through Pearson VUE and the Texas Department of Insurance.'},
 'home': {'title':'TDI: Home insurance guide','url':'https://www.tdi.texas.gov/pubs/consumer/cb025.html'},
 'auto': {'title':'OPIC: Auto insurance basics','url':'https://www.opic.texas.gov/auto-insurance/basics/'},
 'commercial': {'title':'TDI: Commercial property insurance guide','url':'https://www.tdi.texas.gov/pubs/consumer/cb021.html'},
 'business': {'title':'TDI: Business interruption insurance','url':'https://www.tdi.texas.gov/general/business-insurance.html'},
 '542': {'title':'Texas Insurance Code Chapter 542','url':'https://statutes.capitol.texas.gov/?code=IN&chapter=IN.542'},
 '541': {'title':'Texas Insurance Code Chapter 541','url':'https://statutes.capitol.texas.gov/?code=IN&chapter=IN.541'},
 '4101': {'title':'Texas Insurance Code Chapter 4101','url':'https://tcss.legis.texas.gov/resources/IN/htm/IN.4101.htm'},
 '4102': {'title':'Texas Insurance Code Chapter 4102','url':'https://statutes.capitol.texas.gov/?code=IN&chapter=IN.4102'},
 'ce': {'title':'TDI: Continuing education information','url':'https://www.tdi.texas.gov/agent/agcehome.html'},
 'licensing': {'title':'TDI: All lines adjuster licensing','url':'https://www.tdi.texas.gov/agent/adjuster-all-lines-apply.html'},
 'wc': {'title':'TDI: Workers compensation benefits','url':'https://www.tdi.texas.gov/wc/employee/benefits.html'},
 'tibs': {'title':'TDI: Temporary income benefits','url':'https://tdi.texas.gov/wc/employee/tempben.html'},
 '408': {'title':'Texas Labor Code Chapter 408','url':'https://tcss.legis.texas.gov/resources/LA/htm/LA.408.htm'},
}
DOMAINS = [
 {'id':'products','name':'Products & coverages','official':'General property and casualty insurance product knowledge pertinent to adjusters','weight':40,'items':60,'color':'#28776b'},
 {'id':'concepts','name':'Terms & concepts','official':'Insurance terms and related concepts','weight':40,'items':60,'color':'#a77539'},
 {'id':'texas','name':'Texas law & workers comp','official':'Texas statutes and rules pertinent to property and casualty adjusting','weight':20,'items':30,'color':'#5b6f97'},
]
SECTIONS=[]
CARDS=[]
def section(domain, ident, title, intro, ref, source, rows):
    """Rows: front | answer | optional three semicolon-separated distractors.
    General insurance statements describe common forms, not every Texas policy."""
    s={'id':ident,'domain':domain,'title':title,'intro':intro,'ruleRef':ref,'source':source,'cardIds':[]}
    for line in rows.strip().splitlines():
        parts=[x.strip() for x in line.split('|')]
        front,back=parts[:2]
        ident_card=f'{ident}_{len(s["cardIds"])+1:02}'
        c={'id':ident_card,'domain':domain,'category':next(d['name'] for d in DOMAINS if d['id']==domain),'subtopic':title,'front':front,'back':back,'ruleRef':ref,'source':source,'outlineTopic':ident,'reviewedAt':'2026-10-28','provenance':'Original study prompt; no commercial flashcard deck copied.'}
        if len(parts)>2:
            c['options']=[back]+[x.strip() for x in parts[2].split(';')]
            c['correctIndex']=0
            c['explanation']=back
        CARDS.append(c); s['cardIds'].append(ident_card)
    SECTIONS.append(s)

section('products','I.A','Fire policies & loss duties',
 'Read the insuring agreement, covered property, causes of loss, exclusions, conditions, and endorsements in that order. A loss is not covered merely because it is sudden. The named form and its wording control.',
 'Outline I.A; general property forms','outline', '''
What does a named-perils property form cover? | Loss caused by a peril specifically listed, subject to the rest of the policy. | Every loss unless excluded; Every accidental event without conditions; Only liability losses
What does an open-perils property form cover? | Direct physical loss unless excluded or limited by the policy. | Only fire and lightning; Every loss without exceptions; Only perils listed by name
What is the purpose of a proof of loss? | A formal statement of claim facts and the amount sought, as the policy requires. | A guarantee of automatic payment; A substitute for buying coverage; A release of all insurer defenses
What should an insured do to protect property after a covered loss? | Take reasonable steps to prevent further damage and keep records of expenses. | Discard all evidence immediately; Wait for a coverage decision before any protection; Make avoidable damage worse
What does a property appraisal provision ordinarily resolve? | A disagreement over the amount of loss, subject to the policy and applicable law. | Every legal coverage issue automatically; The insured's criminal liability; The insurer's licensing status
What belongs in a loss inventory? | A record of damaged property, quantities, values, and available supporting documents.
''')
section('products','I.B','Personal & commercial auto',
 'Separate injury or damage you cause to others from physical damage to the insured auto. In commercial auto, covered-auto symbols and who qualifies as an insured matter. A business use is not a guarantee that a personal auto form will respond.',
 'Outline I.B; auto policy coverage grants','auto','''
Auto liability primarily covers what? | The insured's legal responsibility for covered injury or property damage to others. | Routine maintenance of the insured auto; Mechanical breakdown of the insured auto; Every loss of the insured's own wages
Which auto coverage usually applies when the insured vehicle hits a pole? | Collision coverage, subject to its deductible and terms. | Comprehensive coverage in every case; Homeowners Coverage E; Workers compensation
Which auto coverage usually applies when hail damages the insured car? | Comprehensive (other than collision), subject to its terms. | Collision coverage only; Bodily injury liability; Employers liability
What do commercial auto covered-auto symbols identify? | The types of autos insured for a particular coverage. | A universal deductible for all autos; The driver's license class only; The insurer's credit rating
What is uninsured/underinsured motorist coverage designed for? | Covered losses caused by a legally responsible driver with no insurance or insufficient insurance, subject to the policy.
How does liability differ from medical payments coverage? | Liability depends on covered legal responsibility; medical payments has a separate grant for covered medical expenses.
''')
section('products','I.C','Homeowners forms & coverages',
 'Use standard ISO forms as a study model. HO-2 is broad named-perils; HO-3 ordinarily uses open perils on the dwelling and named perils on contents; HO-5 commonly broadens contents to open perils. Endorsements and Texas insurer forms can change that pattern.',
 'Outline I.C; standard ISO homeowners form concepts','outline','''
Which standard homeowners form is intended for a tenant? | HO-4. | HO-6; Commercial auto; Ocean marine hull
Which standard homeowners form is designed for a condominium unit owner? | HO-6. | HO-4; Installation floater; Commercial crime
Under the common ISO HO-3 pattern, how are dwelling and contents perils covered? | Open perils on the dwelling and named perils on contents, subject to the form. | Named perils on dwelling and open perils on contents; All risks without exclusions on both; Neither can be insured
Under common ISO forms, what is a key HO-5 distinction from HO-3? | Broader open-perils treatment of personal property, subject to exclusions. | It is only a renters form; It covers only earthquake; It eliminates every deductible
In common ISO homeowners forms, what is Coverage A? | The dwelling. | Personal liability; Medical payments to others; Personal property only
In common ISO homeowners forms, what is Coverage B? | Other structures. | The insured's legal liability; Living expenses only; Personal autos
In common ISO homeowners forms, what is Coverage C? | Personal property. | The land's market value; Personal liability only; Workers compensation
In common ISO homeowners forms, what is Coverage D? | Loss of use, including covered additional living expenses under the form. | Scheduled auto liability; Every business loss; The dwelling foundation only
What are common ISO homeowners Coverages E and F? | Personal liability and medical payments to others, respectively.
Why check special limits of liability? | Some property categories have sublimits that can be lower than the overall contents limit.
Does an open-perils homeowners form automatically cover flood? | No. Flood is commonly excluded and requires separate coverage or a specific coverage grant.
''')
section('products','I.D','Commercial property, packages & crime',
 'Distinguish the property coverage form from the cause-of-loss form. A package combines coverage parts; the businessowners policy bundles eligible business risks. Equipment breakdown addresses covered equipment events that ordinary property coverage may exclude.',
 'Outline I.D; commercial form concepts','commercial','''
What is a Commercial Package Policy (CPP)? | A policy combining two or more eligible commercial coverage parts. | A personal auto endorsement only; A mandatory federal flood policy; A life policy
What is a businessowners policy (BOP)? | A package for eligible businesses commonly combining property and liability coverages. | A guarantee against every business loss; A workers compensation policy only; An ocean marine hull form
Equipment breakdown coverage primarily concerns what? | Covered sudden equipment breakdown events under its form. | Normal wear automatically in every case; Every market decline; Employee bodily injury only
Commercial crime coverage is designed for what kind of exposure? | Specified crime losses such as covered employee theft, subject to the chosen insuring agreements. | Every business dispute; Every liability lawsuit; Ordinary wear of machinery
What does commercial property coverage primarily insure? | Covered damage to the building or business property described in the policy.
Why read the causes-of-loss form separately? | It states which causes of damage are insured or excluded; the property form alone is not the whole coverage analysis.
''')
section('products','I.E','Inland marine & floaters',
 'Inland marine is useful for movable property and specialized transit or installation exposures. Match the property, location, valuation basis, covered causes, and limits instead of assuming a floater follows property everywhere.',
 'Outline I.E; general inland marine forms','outline','''
What is a common purpose of a personal articles floater? | Specialized coverage for scheduled valuable personal property, subject to its terms. | Insuring a ship's crew liability only; Replacing workers compensation; Guaranteeing investment returns
What exposure does an installation floater commonly cover? | Covered property or materials being installed, subject to the form's transit and installation terms. | Every liability arising from an auto; Only the completed building after all work; Disability income unrelated to work
What is a typical inland marine exposure? | Movable equipment or property in transit on land.
''')
section('products','I.F','Ocean marine',
 'Separate physical damage to a vessel (hull), physical damage to goods (cargo), and covered maritime liability (P&I). Average in marine insurance refers to loss, not an arithmetic average of claim payments.',
 'Outline I.F; general ocean marine forms','outline','''
What does ocean marine hull insurance primarily cover? | Covered physical loss of or damage to the vessel. | Workers compensation for every employee; All inland buildings; Only customer credit risk
What is protection and indemnity (P&I) generally associated with? | Specified maritime liabilities of the shipowner. | A tenant's household contents; Crop yields; Auto collision only
What is general average? | An extraordinary voluntary sacrifice or expense for common maritime safety, shared by benefiting interests under applicable rules. | Any partial loss paid only by one cargo owner; The mean of all repair estimates; A deductible on a homeowners policy
What is particular average? | A partial loss borne by the particular affected interest, rather than a shared general-average sacrifice.
What does the running-down clause concern? | Collision liability under the applicable marine hull wording; the extent of coverage depends on that wording.
''')
section('products','I.G','Extra coverages & exclusions',
 'Do not treat a coverage name as a complete contract. Check the trigger, waiting period, exclusions, limits, and restoration period. A direct physical loss requirement may be central to business income coverage.',
 'Outline I.G; time-element and specialty coverages','business','''
What does business income (interruption) insurance generally address? | Covered income loss during interruption caused by qualifying physical loss or damage. | Every drop in sales without a covered trigger; Wear and tear repairs only; Every employee's retirement benefits
What does extra expense coverage generally address? | Qualifying extra costs to continue operations or reduce a covered interruption. | Every routine operating expense forever; Criminal fines in every case; An unrelated home mortgage
What is the purpose of ordinance or law coverage? | Addressing specified increased costs or loss caused by enforcement of building laws after a covered event. | Covering all government penalties; Insuring all intentional code violations; Replacing commercial auto insurance
What does garagekeepers coverage commonly concern? | Covered damage to customers' autos in the insured's care, custody, or control under the selected form. | Only the garage owner's health; Every road liability of any driver; All household contents
What should be checked before treating an umbrella policy as available? | The covered claim, required underlying insurance, limits, exclusions, and any retained limit.
Why insure valuable papers and records separately? | Recovery or reconstruction costs may need specialized coverage and may be subject to special limits.
What must you check for yacht, boatowners, and aviation losses? | The insured craft, permitted uses and operators, navigation or territory limits, exclusions, and applicable endorsements.
''')
section('products','I.H','Bonds, E&O & liability distinctions',
 'A surety bond involves a principal, obligee, and surety. Professional liability addresses covered professional mistakes. CGL is useful background for distinguishing premises and operations liability from professional and auto exposures; the supplied All Lines outline gives no separate CGL count.',
 'Outline I.H; CGL comparison is supplemental','outline','''
Who are the three parties to a surety bond? | Principal, obligee, and surety. | Insured, beneficiary, and doctor; Appraiser, umpire, and claimant; Driver, passenger, and pedestrian
Errors and omissions insurance chiefly concerns what? | Covered liability from professional errors or omissions. | Physical damage to every owned building; Every intentional dishonest act; Normal auto maintenance
How does CGL differ from commercial property? | CGL addresses covered third-party liability; property coverage addresses covered damage to insured property.
''')

section('concepts','II.A','Risk, causes & legal responsibility',
 'For each scenario identify the cause of loss (peril), a condition increasing its chance or severity (hazard), and the resulting loss. For negligence use duty, breach, causation, and damages. A coverage question still requires the actual policy.',
 'Outline II.A, H, V, Y-Z, EE, GG, KK; general insurance concepts','outline','''
What is a peril? | A cause of loss, such as fire. | A condition increasing loss likelihood; The amount of a deductible; A promise to pay all losses
What is a hazard? | A condition that increases the chance or severity of loss. | The actual cause of loss only; A policy limit; An appraisal award
What is pure risk? | The possibility of loss or no loss, without a gain outcome. | A guaranteed profit; Only a chance of gain; An insured's premium payment
What four elements are commonly needed for negligence? | Duty, breach, causation, and damages. | Premium, binder, deductible, and limit; Offer, salvage, coinsurance, and renewal; Fire, flood, wind, and theft
What is vicarious liability? | Legal responsibility for another person's acts under a recognized relationship. | Liability only for your own deliberate acts; The elimination of all employer liability; A property valuation method
What does strict liability mean? | Liability that may be imposed without proving negligence, where the law provides. | Automatic coverage for every act; Liability only after a criminal conviction; A higher property deductible
What is proximate cause? | A legally sufficient causal connection between conduct or an event and the resulting injury or loss.
What is an occurrence under many liability forms? | An accident, including continuous or repeated exposure to substantially the same general harmful conditions, as defined by the policy.
''')
section('concepts','II.B','Valuation, limits & formulas',
 'Work in this order: covered property and loss, applicable valuation basis, limit or sublimit, coinsurance if applicable, then deductible as the form directs. Market value, replacement cost, and actual cash value are different ideas. The following arithmetic examples state their assumptions.',
 'Outline II.F-G, I, K, N-P, FF; general valuation concepts','home','''
In the common depreciation method, what is actual cash value (ACV)? | Replacement cost minus depreciation, subject to the policy's valuation wording. | Replacement cost plus depreciation; Market value plus deductible; Purchase price plus interest
An item has RCV of $10,000 and $2,000 depreciation. What is ACV before any deductible? | $8,000. | $12,000; $10,000; $2,000
A covered ACV loss is $8,000 with a $1,000 deductible and sufficient limits. What is the payment, assuming no other adjustments? | $7,000. | $9,000; $8,000; $1,000
What does replacement cost valuation ordinarily omit? | Deduction for depreciation, subject to the policy's settlement conditions. | All policy limits; Every deductible; All coverage exclusions
What is a deductible? | The portion of a covered loss retained by the insured under the policy. | The maximum the insurer ever pays; A premium refund; An appraiser's fee only
What is the usual property coinsurance calculation, before deductible and limits? | Insurance carried divided by insurance required, multiplied by the covered loss. | Required divided by carried times premium; Covered loss plus depreciation; Policy limit multiplied by deductible
A building is worth $500,000 with 80% coinsurance. How much insurance is required to satisfy that percentage? | $400,000. | $500,000; $100,000; $625,000
Required insurance is $400,000; carried is $300,000; covered loss is $100,000. What is the coinsurance result before deductible and limits? | $75,000. | $100,000; $25,000; $133,333
What is indemnity? | Restoring the insured financially after a covered loss within the contract, rather than creating a profit.
What is a valued policy? | A policy with an agreed valuation used for qualifying losses as its terms and applicable law provide.
What is an agreed value provision? | An agreement about value whose effect, including any suspension of coinsurance, depends on its specific wording.
How does fair market value differ from replacement cost? | Market value concerns exchange price; replacement cost concerns the current cost to replace with comparable property.
''')
section('concepts','II.C','Claim rights & dispute tools',
 'Do not confuse loss amount with coverage. Appraisal commonly addresses valuation; arbitration depends on the agreement. Reservation of rights lets an insurer investigate or defend while preserving specified coverage positions, subject to law.',
 'Outline II.B, D-E, J, R-T, X, CC','outline','''
What is subrogation? | The insurer's right, after payment, to pursue a responsible third party to the extent permitted. | A right to collect two full recoveries for one loss; A waiver of every deductible; A change in the insured property
What is salvage? | Remaining property value after a loss, with rights determined by the policy and settlement. | The total annual premium; A criminal penalty; The automatic replacement cost of all property
What is a reservation of rights? | Notice preserving specified coverage defenses while the insurer handles a claim, subject to law. | An unconditional admission that every loss is covered; A policy cancellation in every case; A proof of loss signed by an appraiser
What is waiver? | Intentional relinquishment of a known right. | A loss valuation formula; A written premium invoice; An automatic renewal provision
What is estoppel? | A legal bar to a position in appropriate circumstances because of conduct and another party's reasonable detrimental reliance. | A coinsurance percentage; Any ordinary deductible; A synonym for burglary
How does arbitration differ from appraisal? | Arbitration resolves disputes within the agreement's scope; appraisal ordinarily values loss under the policy.
What does a non-waiver agreement aim to do? | Preserve parties' rights during claim investigation; its effectiveness depends on its wording and applicable law.
What does other insurance wording determine? | How applicable policies share or prioritize a covered loss, including primary, excess, or pro rata treatment.
''')
section('concepts','II.D','Policy structure & contract law',
 'Declarations identify the insured risk. The insuring agreement grants coverage. Conditions impose duties. Exclusions remove coverage, and endorsements modify wording. Always read definitions and the entire form together.',
 'Outline II.C, W, AA-BB, DD, LL','outline','''
Which policy part normally identifies the named insured, limits, and policy period? | Declarations. | Exclusions only; An appraisal award; A salvage receipt
Which policy part states the basic coverage promise? | The insuring agreement. | A repair invoice; A cancellation request; The insured's inventory
Which policy part states obligations such as notice and cooperation? | Conditions. | A market valuation report; The insurer's advertising; An unrelated endorsement title
What is an endorsement? | A policy amendment that can add, restrict, or otherwise change coverage. | A guarantee that every claim is payable; An automatic proof of loss; A premium tax
What is a binder? | Temporary evidence of insurance pending issuance of the policy, subject to its terms. | A permanent promise of unlimited insurance; A proof of depreciation; A court's negligence finding
What is insurable interest in property? | A financial or other legally recognized interest that would be harmed by its loss; relevant timing depends on law.
What is a representation? | A statement of fact used in insurance formation; consequences of inaccuracy depend on materiality, wording, and law.
What is a warranty in insurance? | A statement or promise given the significance assigned by the contract and governing law; do not assume every breach always voids coverage.
What is a liberalization clause intended to do? | Extend certain broadened coverage to existing policies when its stated conditions are met.
Why do mortgagee provisions matter? | A mortgagee may have separate protection and notice rights under the policy and law.
''')
section('concepts','II.E','Loss distinctions & policy status',
 'Cancellation ends coverage before expiration; nonrenewal concerns the next term. Vacancy differs from merely being temporarily unoccupied. Use the form definitions and stated time periods instead of memorizing one universal vacancy rule.',
 'Outline II.L-M, Q, U, HH-JJ, MM','outline','''
How does cancellation differ from nonrenewal? | Cancellation ends a policy before normal expiration; nonrenewal declines the next term. | Both always mean a loss is excluded; Cancellation always creates a new term; Nonrenewal is an appraisal process
How does robbery commonly differ from burglary? | Robbery involves force or threat against a person; burglary commonly involves unlawful entry as the form defines it. | Robbery is only accidental loss; Burglary requires an auto crash; They always have identical definitions
What is theft? | A broader concept of unlawful taking, subject to the policy definition and exclusions.
What is constructive total loss? | A loss treated as total under the governing contract or law although some property remains; the economic test depends on context.
What does admitted insurer mean? | An insurer authorized or licensed to transact the relevant business in the state.
Does nonadmitted automatically mean illegal? | No. Eligible surplus lines placements can be lawful under specific requirements.
What are compensatory damages? | Damages intended to compensate for actual loss; punitive or exemplary damages serve a different purpose and have separate coverage issues.
''')

section('texas','III.A','Adjuster licensing & oversight',
 'Keep insurer adjusters under Chapter 4101 separate from public adjusters under Chapter 4102. Read the exceptions before deciding a person needs a license. Study commissioner powers, record examination, hearings, sanctions, and cease-and-desist authority from the outline reference map.',
 'TIC 4101.001-.002, .051-.059, .061, .101, .202-.203; 28 TAC 19.601-.602, 19.1001-.1018','licensing','''
Which Texas Insurance Code chapter governs insurance adjuster licensing? | Chapter 4101. | Chapter 542 only; Chapter 541 only; Labor Code Chapter 408
Which Texas Insurance Code chapter governs public insurance adjusters? | Chapter 4102. | Chapter 4004 only; Labor Code Chapter 406; Chapter 542 only
What is the general CE requirement for a Texas all lines adjuster subject to CE? | 24 hours per two-year license period, including 3 hours of ethics, subject to exemptions. | 24 hours every month; 3 hours total every two years; 12 hours once for a lifetime
Which designation is one recognized route to an exam exemption? | Associate in Claims (AIC), subject to the applicable licensing requirements. | Any employer badge; Any college attendance; A driver's license
How long is the all lines emergency adjuster license described by TDI? | 90 days. | 10 days; Five years; Permanent without renewal
Does passing the exam alone authorize a person to act as a licensed adjuster? | No. The applicant must complete licensing requirements and obtain the required license.
What is a designated home state adjuster concept? | A qualifying nonresident uses a designated licensing state when the person's home state does not license adjusters, under applicable rules.
What does TDI say about temporary all lines adjuster licenses? | A temporary license is not offered; distinguish the separate emergency license.
''')
section('texas','III.B','Texas claim handling deadlines',
 'Prompt payment rules here concern applicable first-party claims under TIC Chapter 542, Subchapter B. Match the trigger and day type. Do not apply this timeline indiscriminately to liability claims or workers compensation. Specific exceptions and catastrophe extensions can change it.',
 'TIC 542.051-.061; 542.003','542','''
Under TIC 542.055, what is the ordinary deadline to acknowledge, begin investigation, and request needed items after notice of claim? | By the 15th day after receipt of notice (calendar days), subject to applicable exceptions. | 15 business days in every case; 45 calendar days in every case; Five business days in every case
Under TIC 542.056(a), what is the ordinary deadline to accept or reject after receiving all required claim items? | By the 15th business day after receipt, subject to statutory exceptions. | 15 calendar days without exceptions; 30 business days in all cases; Five calendar days
Under TIC 542.057(a), what is the ordinary payment deadline after notice that a claim will be paid? | By the fifth business day after notice, subject to statutory exceptions. | 15 calendar days in all cases; 30 calendar days in all cases; 45 business days
If the insurer timely explains why it needs more time under TIC 542.056(d), when must it accept or reject? | By the 45th day after that notice (calendar days). | 45 business days after the loss; 60 business days after the policy starts; No further deadline exists
For an eligible surplus lines insurer under TIC 542.055, what is the initial claim-handling deadline? | By the 30th business day after notice. | Five calendar days; 15 calendar days in every case; 90 calendar days
Under TIC 542.057(c), what is the eligible surplus lines payment deadline after the relevant notice or claimant act? | By the 20th business day. | By the fifth calendar day; One year later; No deadline applies
What should an insurer's written rejection under TIC 542.056 state? | The reasons for rejecting the claim.
What is the arson exception in TIC 542.056(b)? | With a reasonable basis to believe the loss resulted from arson, the acceptance/rejection deadline is the 30th day after required items are received.
What happens if payment is conditioned on the claimant performing an act? | Under 542.057(b), the ordinary five-business-day payment clock runs after that act; surplus lines has its separate rule.
How does TIC 542.051 define business day? | A day other than Saturday, Sunday, or a holiday recognized by Texas.
What is an example of an unfair claim settlement practice? | Failing to attempt a prompt, fair, equitable settlement when liability is reasonably clear, as described in TIC 542.003.
''')
section('texas','III.C','Conduct & prohibited practices',
 'Study unfair claim settlement practices, misrepresentation, defamation, and role conflicts. An adjuster should document facts and policy grounds, investigate fairly, and keep insureds informed. A public adjuster represents the insured; that role differs from an insurer adjuster.',
 'TIC 541.053; 542.001-.014, .151-.154; 4102.163; 28 TAC 21.4, 21.201-.205','4102','''
Under TIC 4102.163, may a contractor act as a public adjuster for property where it provides or may provide contracting services? | No, even if it holds a public adjuster license. | Yes if licensed as a public adjuster; Yes if the insured signs any waiver; Yes for every catastrophe claim
What does TIC 541.053 address? | Defamation involving false or maliciously critical statements about an insurer's financial condition, as the statute specifies.
What is the central role difference between an insurer adjuster and a public adjuster? | An insurer adjuster works on the insurer side; a public adjuster is retained to represent the insured, subject to licensing law.
''')
section('texas','III.D','Workers compensation essentials',
 'Keep Texas Labor Code references separate from the Insurance Code. Workers compensation concerns covered work-related injury or illness, medical benefits, and qualifying income or death benefits. Disability is a wage-earning concept; impairment and maximum medical improvement are different concepts.',
 'Texas Labor Code 401.011-.013; 403.007; 406.003, .032, .091; 408.041-.047, .082, .101-.105, .150, .181-.187; 409.021-.024','tibs','''
For Texas workers compensation income benefits, what is the general initial waiting period? | The first seven days of disability; income benefits generally accrue beginning on day eight. | No waiting period for income benefits; 30 calendar days; 90 business days
When can Texas workers compensation income benefits include the initial waiting week? | When disability continues for two weeks or longer. | Only after a full year; Never; After any one day of disability
Does the seven-day workers compensation income waiting period postpone necessary covered medical care? | No. It concerns income benefits, not a seven-day delay of covered medical benefits.
What is disability in Texas workers compensation? | Inability, because of a compensable injury, to obtain and retain employment at wages equivalent to preinjury wages.
What does maximum medical improvement (MMI) mean? | The earliest applicable statutory point: no further material recovery reasonably anticipated, or the statutory time limit, subject to exceptions.
What is average weekly wage (AWW) used for? | Calculating qualifying income and death benefits under statutory methods and limits.
What is a compensable injury? | An injury arising out of and in the course and scope of employment for which compensation is payable under the workers compensation law.
What is a key distinction between workers compensation and employers liability insurance? | Workers compensation pays statutory benefits; employers liability addresses covered employer liability under that separate coverage part.
Which workers compensation benefit families should you distinguish? | Medical, temporary income, impairment income, supplemental income, lifetime income, and death/burial benefits, with separate eligibility rules.
What is the Subsequent Injury Fund reference in the outline? | Texas Labor Code 403.007; study the fund's statutory purpose and authorized payments rather than treating it as a standard policy coverage.
''')

# Specific legal references within broad guide sections.
specific_refs = {
 'III.A_02':('TIC Chapter 4102','4102'),
 'III.A_03':('TIC 4101.059; 4004.053-.054; 28 TAC 19.1003','ce'),
 'III.A_04':('28 TAC 19.602; TDI all lines exam exemptions','licensing'),
 'III.A_05':('TIC 4101.101; TDI emergency adjuster license','licensing'),
 'III.C_02':('TIC 541.053','541'),
 'III.D_01':('Texas Labor Code 408.082','408'),
 'III.D_02':('Texas Labor Code 408.082(c)','408'),
 'III.D_03':('Texas Labor Code 408.082; TDI benefits guidance','wc'),
 'III.D_04':('Texas Labor Code 401.011(16)','wc'),
 'III.D_05':('Texas Labor Code 401.011(30)','wc'),
 'III.D_06':('Texas Labor Code 408.041-.047','408'),
 'III.D_07':('Texas Labor Code 401.011(10)','wc'),
 'III.D_10':('Texas Labor Code 403.007','outline'),
}
for c in CARDS:
 if c['id'] in specific_refs:c['ruleRef'],c['source']=specific_refs[c['id']]

QUESTIONS=[]
for c in CARDS:
 if 'options' in c:
  QUESTIONS.append({k:c[k] for k in ['id','category','subtopic','domain','outlineTopic','options','correctIndex','explanation','ruleRef','source','reviewedAt','provenance']} | {'question':c['front']})

REFERENCE_MAP = [
 ['III.A.1','Adjuster / designated home state','TIC 4101.001, .051-.054, .057, .101; 28 TAC 19.601-.602'],
 ['III.A.2','Exemptions','TIC 4101.002'],
 ['III.A.3','Continuing education','TIC 4101.059; 28 TAC 19.1001-.1018'],
 ['III.A.4-5','Denial, renewal, expiration, discipline','TIC 4101.061, .202-.203'],
 ['III.A.6','Notifications to TDI','TIC 4001.252; 28 TAC 1.502; TIC 4005.101-.102'],
 ['III.A.7.a','Commissioner powers and duties','TIC 31.001, .002, .021; 201.004; 404.051-.053; 481.001-.009; 491.051-.052; 521.003-.004; 4001.005; 86.001-.002'],
 ['III.A.7.b-e','Records, hearings, penalties, cease and desist','TIC 38.001; 401.051-.062; 82.001-.056; 4005.102; 546.151; 83.051-.054'],
 ['III.B','Marketing and claims practices','TIC 542.151-.154; 542.001-.014, .051-.061; 28 TAC 21.201-.205, 21.4; TIC 541.053'],
 ['III.C','Functions and prohibited conduct','TIC 4101.001-.002; 4102.163'],
 ['III.D.1','Workers comp definitions','Labor Code 401.011-.013'],
 ['III.D.2-4','Who is covered / employer coverage and election','Labor Code 406.091; 401.022; 406.003, .033 (406.003 also printed for employer election)'],
 ['III.D.5-7','AWW, waiting period, injuries','Labor Code 408.041-.047, .082; 401.011; 406.032; 408.181'],
 ['III.D.8','Benefits (reference map)','Labor Code 401.011; 409.021-.024; 408.004; 408.041-.047, 061-.064, .081-.08; 408.101-.105; 408.150; 408.181-.187'],
 ['III.D.9','Subsequent Injury Fund','Labor Code 403.007'],
]

CHEAT = [
 {'title':'The exam map','items':['150 scoreable questions. Products: 40% = 60; terms/concepts: 40% = 60; Texas law including workers comp: 20% = 30. Counts are calculated from the printed weights.','No separate official count is given for homeowners, PAP, CGL, or workers comp. Study across every listed topic.']},
 {'title':'The 15 / 15 / 5 clock','items':['542.055: initial acknowledgement, investigation, and request by day 15 after notice - calendar days ordinarily.','542.056: decision by business day 15 after ALL required items. Rejection must give reasons.','542.057: pay by business day 5 after payment notice, or qualifying claimant act.','Eligible surplus lines: initial 30 business days; payment 20 business days. Arson: decision within 30 calendar days. Timely extra-time notice: decision within 45 calendar days after notice.','Applicable first-party claims only. Check statutory exceptions, including catastrophe provisions; do not substitute this clock for workers comp rules.']},
 {'title':'Valuation math','items':['Common ACV method = RCV - depreciation. ACV $8,000 less $1,000 deductible = $7,000, assuming sufficient limits and no other adjustments.','Coinsurance required = value x percentage. Settlement before deductible/limits = (carried / required) x covered loss, subject to the form.','Example: $500,000 x 80% = $400,000 required. Carry $300,000 and sustain $100,000 covered loss: $75,000 before deductible/limits.','Replacement cost does not mean unlimited coverage or automatic payment before repair. Check settlement conditions.']},
 {'title':'Homeowners & auto','items':['Common ISO forms: HO-2 broad named perils; HO-3 open dwelling / named contents; HO-4 tenant; HO-5 broader open-perils contents; HO-6 condo. Actual forms and endorsements control.','A dwelling; B other structures; C contents; D loss of use; E personal liability; F medical payments to others, under common ISO forms.','Auto: liability = covered damage/injury to others; collision = upset/impact; comprehensive = other than collision. Flood is commonly excluded by homeowners forms.']},
 {'title':'Pairs to keep separate','items':['Peril = cause; hazard = condition increasing chance/severity; negligence = duty + breach + causation + damages.','Appraisal usually values loss; arbitration depends on the agreement. Subrogation recovers from responsible third parties; salvage is remaining property.','Declarations identify; agreement grants; conditions require; exclusions remove; endorsements change.','Cancellation ends the current term early; nonrenewal concerns the next term. Strict liability can exist without proof of negligence; vicarious liability is responsibility for another.']},
 {'title':'Commercial & marine','items':['CPP combines coverage parts; BOP packages eligible business risks. Equipment breakdown and commercial crime have separate triggers.','Business income: qualifying interruption after covered damage; extra expense: qualifying costs to continue operations. Check restoration period.','Inland marine: movable property, transit, floaters. Ocean marine: hull, cargo, P&I. General average shares qualifying common-safety sacrifice; particular average falls on the affected interest.','Bonds: principal / obligee / surety. E&O: professional mistakes. Garagekeepers: customers autos in care, custody, or control under the form.']},
 {'title':'Licensing & conduct','items':['4101 = insurance adjusters; 4102 = public adjusters; 541 = unfair/deceptive practices; 542 = claims handling.','General CE: 24 hours per two-year period including 3 ethics, subject to exemptions. Passing an exam is not itself a license.','4102.163: contractor cannot act as public adjuster on property where it provides or may provide contracting work, even with a license.']},
 {'title':'Workers comp','items':['Income waiting period: 7 days; generally starts day 8; initial week becomes payable if disability lasts two weeks or longer. This is not a medical-care waiting period.','Disability concerns wage-earning capacity after compensable injury. MMI concerns recovery/statutory endpoint. AWW is a benefit calculation input.','Do not mix first-party Chapter 542 clocks with Labor Code claims and benefit procedures. Check benefit type, eligibility, limits, and injury-date rules.']},
]

content={'version':1,'title':'Texas All Lines Adjuster','examCode':'InsTX-ALAdj16','effectiveDate':'2026-09-01','checkedAt':'2026-10-28','domains':DOMAINS,'sources':SOURCES,'sections':SECTIONS,'cards':CARDS,'questions':QUESTIONS,'references':REFERENCE_MAP,'cheat':CHEAT,
 'notes':['The third-party exam outline used for topic scope is not distributed with this project. Verify current requirements through Pearson VUE and the Texas Department of Insurance.','General form notes describe common insurance concepts, not universal coverage promises. Verify the form edition and endorsements.','Original learning prompts are a starter bank, not actual exam questions or a complete official preparation course. No public Quizlet/Brainscape exports were supplied or copied.','The outline reference map retains ambiguous workers compensation citations (including an incomplete 408.081-.08 range and 408.004 under Medical). Use current statutes for substantive rules.']}
(OUT/'study-content.json').write_text(json.dumps(content,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'question-bank.json').write_text(json.dumps(QUESTIONS,ensure_ascii=False,indent=2),encoding='utf-8')
(OUT/'flashcards.json').write_text(json.dumps(CARDS,ensure_ascii=False,indent=2),encoding='utf-8')
(ROOT/'bank.js').write_text('window.TX_CONTENT = '+json.dumps(content,ensure_ascii=False)+';\n',encoding='utf-8')
with (OUT/'flashcards.tsv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['Front','Back','Category'])
 for c in CARDS:w.writerow([c['front'],c['back']+' ['+c['ruleRef']+']',c['subtopic']])
print(f'Built {len(CARDS)} flashcards, {len(QUESTIONS)} questions, {len(SECTIONS)} guide sections')
for d in DOMAINS: print(d['id'],sum(c['domain']==d['id'] for c in CARDS),'cards',sum(q['domain']==d['id'] for q in QUESTIONS),'questions')

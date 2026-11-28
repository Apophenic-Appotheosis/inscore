# Part B. Packaged calculators

These are entries 121–140 of the combined study index. Vocabulary entries 1–120 are in [INDEX.md](INDEX.md) when that file is present. Each formula is in a fenced block so it can be copied as a unit.

Rules below are the ones stated in the linked statute, regulation, or glossary. Where a form or an insurer's table supplies a number the public source does not fix, the entry says so instead of inventing a figure.

## 121. Coinsurance penalty

**Name.** Coinsurance penalty

**Common name.** Did-not-insure-to-value penalty; the 80% clause

**Keywords.** coinsurance, insurance to value, penalty, limit, deductible, property

**Article.** [IRMI, coinsurance provision](https://www.irmi.com/term/insurance-definitions/coinsurance)

**Calculation.** IRMI states the insured recovers no more than the loss multiplied by (insurance carried ÷ insurance required), less the deductible. Insurance required is the property's value on the date of loss multiplied by the coinsurance percentage. The unpaid part of the loss is the coinsurance penalty. Many commercial forms use 80 percent. If carried insurance is at least the required amount, the ratio is not a penalty: pay the loss minus the deductible, up to the limit.

```
insurance_required = value_on_date_of_loss * coinsurance_percent
ratio = min(1, insurance_carried / insurance_required)
recovery_before_deductible = loss * ratio
payment = max(0, recovery_before_deductible - deductible)
payment = min(payment, insurance_carried)
penalty = loss - payment - deductible   # the part the ratio took away, when ratio < 1
```

Worked example. Value $500,000, 80 percent clause, limit $300,000, loss $40,000, deductible $1,000.

```
insurance_required = 500000 * 0.80 = 400000
ratio = 300000 / 400000 = 0.75
recovery_before_deductible = 40000 * 0.75 = 30000
payment = 30000 - 1000 = 29000
```

The penalty is the $10,000 the ratio removed ($40,000 − $30,000). The insured also pays the $1,000 deductible.

A specific form can apply the deductible before the ratio. Read that form's loss-settlement clause. IRMI's glossary order is ratio first, then deductible.

## 122. Actual cash value

**Name.** Actual cash value

**Common name.** ACV

**Keywords.** actual cash value, replacement cost, depreciation, ACV, RCV

**Article.** [TDI home insurance glossary, actual cash value and depreciation](https://www.tdi.texas.gov/consumer/home-insurance-glossary.html)

**Calculation.** TDI describes actual cash value as replacement cost reduced by depreciation. Depreciation is the loss in value from wear and age.

```
ACV = replacement_cost - depreciation
payment = min(max(0, ACV - deductible), limit)
```

Worked example. A roof costs $12,000 to replace today. Depreciation for age and wear is $4,500. The deductible is $1,000 and the limit is high enough to pay the loss.

```
ACV = 12000 - 4500 = 7500
payment = 7500 - 1000 = 6500
```

## 123. Pro rata other-insurance contribution

**Name.** Pro rata other-insurance contribution

**Common name.** Pro rata sharing; contribution by limits

**Keywords.** pro rata, other insurance, contribution, two policies, limits

**Article.** [IRMI, other insurance clause](https://www.irmi.com/term/insurance-definitions/other-insurance-clause)

**Calculation.** When two policies cover the same loss and both say they share pro rata, each pays in the proportion its limit bears to the total limits. This is the standard limit-ratio share. A policy can instead say it is excess. Use the clause in the form.

```
share = this_policy_limit / (this_policy_limit + other_policy_limit)
payment = min(this_policy_limit, share * loss_after_deductibles)
```

Worked example. Policy A limit $150,000. Policy B limit $450,000. Covered loss $120,000. No deductible left to apply.

```
A_share = 150000 / (150000 + 450000) = 0.25
A_payment = 0.25 * 120000 = 30000
B_payment = 0.75 * 120000 = 90000
```

## 124. Excess other-insurance contribution

**Name.** Excess other-insurance contribution

**Common name.** Excess clause; the policy that pays second

**Keywords.** excess, other insurance, primary, umbrella, exhausted limit

**Article.** [IRMI, other insurance clause](https://www.irmi.com/term/insurance-definitions/other-insurance-clause)

**Calculation.** If the form says it is excess over other valid insurance, it pays only after the primary policy's limit is used up, and then only up to its own limit.

```
primary_payment = min(primary_limit, loss)
excess_payment = min(excess_limit, max(0, loss - primary_payment))
```

Worked example. Primary limit $100,000. Excess limit $1,000,000. Loss $250,000.

```
primary_payment = min(100000, 250000) = 100000
excess_payment = min(1000000, 250000 - 100000) = 150000
```

## 125. Deductible application

**Name.** Deductible application

**Common name.** The part the insured pays first

**Keywords.** deductible, loss, payment, limit

**Article.** [TDI home insurance glossary, deductible](https://www.tdi.texas.gov/consumer/home-insurance-glossary.html)

**Calculation.** TDI describes the deductible as the part of the claim the insured pays. The insurer pays the covered loss minus that amount, and not more than the limit. The payment is never negative.

```
payment = min(limit, max(0, covered_loss - deductible))
insured_out_of_pocket = covered_loss - payment
```

Worked example. Covered loss $4,000. Deductible $1,000. Limit $50,000.

```
payment = min(50000, max(0, 4000 - 1000)) = 3000
insured_out_of_pocket = 1000
```

If the loss is $600 and the deductible is $1,000, the payment is $0.

## 126. Texas average weekly wage

**Name.** Average weekly wage

**Common name.** AWW

**Keywords.** average weekly wage, 13 weeks, workers compensation, Labor Code 408.041

**Article.** [Labor Code §408.041](https://texas.public.law/statutes/tex._labor_code_section_408.041)

**Calculation.** For an employee who worked at least 13 weeks before the injury, the average weekly wage is the wages earned in the 13 consecutive weeks immediately before the injury, divided by 13. If the employee worked fewer than 13 weeks, the statute uses the usual wage of a similar employee. This index does not restate those alternate methods. Do not use a 12-week average.

```
AWW = wages_in_13_weeks_before_injury / 13
```

Worked example. Wages in the 13 weeks before the injury total $15,600.

```
AWW = 15600 / 13 = 1200
```

## 127. Temporary income benefits

**Name.** Temporary income benefits

**Common name.** TIBs

**Keywords.** temporary income benefits, TIBs, 70 percent, 75 percent, post-injury earnings, Labor Code 408.103

**Article.** [Labor Code §408.103](https://texas.public.law/statutes/tex._labor_code_section_408.103)

**Calculation.** The weekly benefit is 70 percent of (average weekly wage minus earnings after the injury). For the first 26 weeks, the rate is 75 percent of that same difference if the employee earns less than $10 an hour. The 75 percent benefit may not exceed the employee's actual earnings for the previous year. Both amounts are subject to the maximum and minimum weekly benefits in §§408.061 and 408.062. If the employer offers a bona fide job the employee can do, post-injury earnings are the wage of that job.

```
wage_loss = max(0, AWW - weekly_earnings_after_injury)
if hourly_wage < 10 and week_number <= 26:
    TIB = 0.75 * wage_loss
    TIB = min(TIB, prior_year_actual_earnings / 52)
else:
    TIB = 0.70 * wage_loss
TIB = min(max_weekly_for_TIBs, max(min_weekly, TIB))
```

Worked example. AWW $1,000. No wages after the injury. The employee earned more than $10 an hour. Ignore the weekly cap for this illustration.

```
TIB = 0.70 * (1000 - 0) = 700
```

Same facts, but the employee earned $8 an hour and this is week 10.

```
TIB = 0.75 * 1000 = 750
```

## 128. Impairment income benefits

**Name.** Impairment income benefits

**Common name.** IIBs

**Keywords.** impairment income benefits, IIBs, 70 percent, three weeks, impairment rating, Labor Code 408.121, 408.126

**Article.** [Labor Code §408.126](https://texas.public.law/statutes/tex._labor_code_section_408.126) (weekly amount) and [§408.121](https://texas.public.law/statutes/tex._labor_code_section_408.121) (how long they last)

**Calculation.** The weekly amount is 70 percent of the average weekly wage, subject to the maximum and minimum. They last three weeks for each percentage point of the impairment rating, and they stop earlier if the employee dies. They start the day after maximum medical improvement.

```
weekly_IIB = 0.70 * AWW
weekly_IIB = min(max_weekly_for_IIBs, max(min_weekly, weekly_IIB))
weeks_paid = 3 * impairment_rating_percentage
```

Worked example. AWW $1,000. Impairment rating 10 percent. Caps ignored.

```
weekly_IIB = 0.70 * 1000 = 700
weeks_paid = 3 * 10 = 30
total = 700 * 30 = 21000
```

## 129. Supplemental income benefits

**Name.** Supplemental income benefits

**Common name.** SIBs

**Keywords.** supplemental income benefits, SIBs, 80 percent, Labor Code 408.144

**Article.** [Labor Code §408.144](https://texas.public.law/statutes/tex._labor_code_section_408.144)

**Calculation.** For a week, the benefit is 80 percent of the difference between 80 percent of the average weekly wage and the wages the employee earned that week. It is calculated quarterly and paid monthly. It cannot exceed the supplemental-income maximum in §408.061. Eligibility (an impairment rating of at least 15 percent, and the work and wage tests in §408.142) is separate from this arithmetic.

```
SIB = 0.80 * max(0, (0.80 * AWW) - wages_earned_that_week)
SIB = min(max_weekly_for_SIBs, SIB)
```

Worked example. AWW $1,000. Wages earned that week $200.

```
SIB = 0.80 * ((0.80 * 1000) - 200)
    = 0.80 * (800 - 200)
    = 0.80 * 600
    = 480
```

## 130. Death benefits

**Name.** Death benefits

**Common name.** Workers' compensation death benefits

**Keywords.** death benefits, 75 percent, average weekly wage, beneficiary, Labor Code 408.181

**Article.** [Labor Code §408.181](https://texas.public.law/statutes/tex._labor_code_section_408.181)

**Calculation.** The weekly death benefit is 75 percent of the employee's average weekly wage, subject to the death-benefit maximum in §408.061 (100 percent of the state average weekly wage). Who receives it, and for how long, is in §§408.182 and 408.183. Those duration rules are not a single formula.

```
weekly_death_benefit = 0.75 * AWW
weekly_death_benefit = min(state_average_weekly_wage, weekly_death_benefit)
```

Worked example. AWW $1,000. The state average weekly wage is higher than $750, so the cap does not cut the benefit.

```
weekly_death_benefit = 0.75 * 1000 = 750
```

## 131. Burial benefits

**Name.** Burial benefits

**Common name.** Funeral benefits

**Keywords.** burial, funeral, 10000, Labor Code 408.186

**Article.** [Labor Code §408.186](https://texas.public.law/statutes/tex._labor_code_section_408.186)

**Calculation.** The carrier pays the person who paid the burial costs the lesser of the actual reasonable burial expenses or $10,000. If the employee died away from the usual place of employment, the carrier also pays the reasonable cost of transporting the body, not more than the cost of transporting it to that usual place.

```
burial_payment = min(actual_reasonable_burial_cost, 10000)
```

Worked example. Reasonable burial cost $12,400.

```
burial_payment = min(12400, 10000) = 10000
```

## 132. Lifetime income benefits

**Name.** Lifetime income benefits

**Common name.** LIBs

**Keywords.** lifetime income benefits, LIBs, 75 percent, three percent, Labor Code 408.161

**Article.** [Labor Code §408.161](https://texas.public.law/statutes/tex._labor_code_section_408.161)

**Calculation.** The weekly amount is 75 percent of the average weekly wage, subject to the lifetime-benefit maximum in §408.061 when payments start. Benefits being paid then increase 3 percent a year, and that annual increase applies even though §408.061 would otherwise cap them. They are paid for the injuries listed in §408.161(a), until death.

```
weekly_LIB_year_1 = min(state_average_weekly_wage, 0.75 * AWW)
weekly_LIB_after_k_increases = weekly_LIB_year_1 * (1.03 ** k)
```

Worked example. AWW $1,000. The first-year cap is above $750. After one annual increase:

```
year_1 = 0.75 * 1000 = 750
year_2 = 750 * 1.03 = 772.50
```

## 133. Weekly benefit floor and ceiling

**Name.** Minimum and maximum weekly income benefits

**Common name.** The SAWW caps

**Keywords.** state average weekly wage, minimum, maximum, SAWW, Labor Code 408.061, 408.062

**Article.** [Labor Code §408.061](https://texas.public.law/statutes/tex._labor_code_section_408.061) and [§408.062](https://texas.public.law/statutes/tex._labor_code_section_408.062)

**Calculation.** The minimum weekly income benefit is 15 percent of the state average weekly wage, rounded to the nearest dollar. The maximum depends on the benefit. Temporary income and death and lifetime benefits cannot exceed 100 percent of the state average weekly wage. Impairment and supplemental benefits cannot exceed 70 percent. The figure in effect on the date of injury applies for the whole time the benefit is payable. The division publishes the dollar caps each year. This formula does not invent that dollar.

```
minimum_weekly = round(0.15 * state_average_weekly_wage)
max_TIB_or_death_or_LIB = round(1.00 * state_average_weekly_wage)
max_IIB_or_SIB = round(0.70 * state_average_weekly_wage)
```

Worked example. State average weekly wage $1,000, used only to show the percents. Use the division's published wage for a real file.

```
minimum_weekly = round(0.15 * 1000) = 150
max_TIB = round(1000) = 1000
max_IIB = round(0.70 * 1000) = 700
```

## 134. Proportionate responsibility recovery

**Name.** Proportionate responsibility

**Common name.** The 51 percent bar; comparative responsibility

**Keywords.** proportionate responsibility, 51 percent, 50 percent, comparative, Civil Practice and Remedies Code 33.001, 33.012

**Article.** [Civil Practice and Remedies Code §33.001](https://texas.public.law/statutes/tex._civ._practice_&_remedies_code_section_33.001) and [§33.012](https://texas.public.law/statutes/tex._civ._practice_&_remedies_code_section_33.012)

**Calculation.** The claimant recovers nothing if the claimant's percentage of responsibility is greater than 50 percent. At 50 percent the claimant still recovers. If the claimant is not barred, the court reduces the damages by the claimant's percentage. Settlements with other persons are then subtracted in dollars under §33.012(b).

```
if claimant_percent > 50:
    recovery = 0
else:
    recovery = damages * (1 - claimant_percent / 100)
    recovery = max(0, recovery - settlement_dollars)
```

Worked example. Damages $100,000. No settlement.

```
at 50 percent: 100000 * (1 - 0.50) = 50000
at 51 percent: 0
at 20 percent: 100000 * 0.80 = 80000
```

## 135. Split-limits allocation

**Name.** Split limits

**Common name.** 30/60/25

**Keywords.** split limits, bodily injury, property damage, per person, per accident, Transportation Code 601.072

**Article.** [Transportation Code §601.072](https://texas.public.law/statutes/tex._transp._code_section_601.072)

**Calculation.** Texas minimum financial responsibility, written as split limits, is $30,000 bodily injury for one person, $60,000 bodily injury for one accident, and $25,000 property damage for one accident. Each person's bodily-injury payment is capped by the per-person limit. The sum of bodily-injury payments is capped by the per-accident limit. Property damage is capped by its own limit. The statute sets those minimums. It does not spell out how to divide the accident cap among several people when their capped claims still exceed it. That division is in the policy.

```
BI_for_one_person = min(that_person_damages, per_person_limit)
BI_for_the_accident = min(sum_of_each_person, per_accident_limit)
PD = min(property_damage, property_damage_limit)
```

Worked example. Limits 30/60/25. One injured person has $40,000 of bodily injury. Property damage is $10,000.

```
BI = min(40000, 30000) = 30000
PD = min(10000, 25000) = 10000
```

Two injured people, $40,000 each. Each is cut to $30,000 by the per-person limit. The sum is $60,000, which equals the accident cap, so each stays at $30,000.

## 136. Pro rata cancellation refund

**Name.** Pro rata cancellation

**Common name.** Pro rata refund; the company's cancellation refund

**Keywords.** pro rata, cancellation, unearned premium, refund

**Article.** [IRMI, pro rata cancellation](https://www.irmi.com/term/insurance-definitions/pro-rata-cancellation)

**Calculation.** IRMI describes a pro rata return as the unearned premium for the days left in the policy, with no extra penalty. Insurer cancellation of a standard fire policy is returned this way. Count the term the policy actually uses. A one-year term is often 365 days. Do not assume 360 unless the form says so.

```
unearned_premium = full_premium * days_remaining / days_in_term
refund = unearned_premium
```

Worked example. Annual premium $1,200. Term 365 days. The insurer cancels with 292 days left.

```
refund = 1200 * 292 / 365 = 960
```

## 137. Short-rate cancellation refund

**Name.** Short-rate cancellation

**Common name.** The penalty when the insured cancels

**Keywords.** short rate, cancellation, unearned premium, penalty, insured cancels

**Article.** [IRMI, short-rate cancellation](https://www.irmi.com/term/insurance-definitions/short-rate-cancellation)

**Calculation.** IRMI describes short-rate cancellation as a return of unearned premium minus a penalty for the insurer's expense, used when the insured cancels. The refund is smaller than a pro rata refund. There is no single Texas statute that sets one penalty percentage for every policy. The percentage or table is in the policy or the insurer's filing. Do not memorize a universal 10 percent or 90 percent factor.

```
pro_rata_unearned = full_premium * days_remaining / days_in_term
refund = pro_rata_unearned - short_rate_penalty
```

**Unverified.** The dollar or percentage amount of `short_rate_penalty` is not a statewide constant. Read the policy's cancellation clause.

## 138. CGL supplementary loss of earnings

**Name.** Supplementary payments, loss of earnings

**Common name.** The $250 a day CGL attendance payment

**Keywords.** supplementary payments, loss of earnings, 250, CGL, CG 00 01, bail bond

**Article.** [ISO CG 00 01 specimen, supplementary payments](https://venueliability.com/Includes/MenueItems/USSIC%20Specimen%20Form.pdf)

**Calculation.** On the current ISO commercial general liability coverage form, supplementary payments include loss of earnings, up to $250 a day, when the insurer asks the insured to attend a trial or hearing. The same form's bail-bond supplementary payment is up to $250, which is a one-time cap, not a daily rate. An older form used $100 a day for earnings. These amounts are in addition to the limit.

```
earnings_payment = min(250 * days_attended_at_insurer_request, actual_lost_earnings)
bail_bond_payment = min(250, actual_bail_bond_premium)
```

Worked example. The insurer asks the insured to attend four days of trial. Lost wages are $1,600.

```
earnings_payment = min(250 * 4, 1600) = min(1000, 1600) = 1000
```

## 139. Prompt-payment interest

**Name.** Prompt-payment damages

**Common name.** The 18 percent penalty; Insurance Code chapter 542 interest

**Keywords.** prompt payment, 18 percent, 542.060, 542A, attorney fees, late claim

**Article.** [Insurance Code §542.060](https://texas.public.law/statutes/tex._ins._code_section_542.060)

**Calculation.** If the insurer is liable for the claim and misses the prompt-payment subchapter, it owes the claim plus interest as damages, and reasonable attorney's fees. For a claim that is not under chapter 542A, the interest is 18 percent a year. For a property-damage claim under chapter 542A, the interest is simple interest at 5 percentage points plus the judgment-interest rate in Finance Code §304.003, and it starts on the date the claim was required to be paid. That judgment rate changes. It is not a fixed number in §542.060.

```
# Claims other than chapter 542A property claims
interest = claim_amount * 0.18 * (days_late / 365)

# Chapter 542A property claims
rate = 0.05 + finance_code_304_003_rate
interest = claim_amount * rate * (days_late / 365)
```

Worked example. A $10,000 liability claim, not a 542A property claim, is paid 90 days late.

```
interest = 10000 * 0.18 * (90 / 365) = 443.84
```

**Unverified as a fixed number.** The chapter 542A add-on rate. Section 542.060(c) points at Finance Code §304.003, which the commissioner resets. Look up the rate in effect on the date of judgment. Do not use 18 percent for a 542A property claim.

## 140. Income-benefit waiting period

**Name.** Accrual of income benefits

**Common name.** The seven-day wait; the two-week retroactive rule

**Keywords.** waiting period, temporary income benefits, eight day, two weeks, Labor Code 408.082

**Article.** [Labor Code §408.082](https://texas.public.law/statutes/tex._labor_code_section_408.082)

**Calculation.** No income benefits are paid unless the disability lasts at least one week. If it lasts longer than one week, weekly income benefits start to accrue on the eighth day. If it lasts two weeks or longer after it begins, compensation is computed from the date the disability began, so the first week is paid too. If the disability does not start on the injury date, count from the date the disability began. Medical benefits are not delayed by this section. The old four-week retroactive rule is not the statute. The example assumes disability starts on the injury date.

```
if disability_days < 7:
    days_paid = 0
elif disability_days < 14:
    days_paid = max(0, disability_days - 7)
else:
    days_paid = disability_days
weekly_benefit_for_those_days = (days_paid / 7) * weekly_TIB
```

Worked example. Weekly TIB $700. Disability starts the day of the injury.

```
disabled 6 days:  days_paid = 0
disabled 8 days:  days_paid = 1,    benefit = 700 * 1/7 = 100
disabled 10 days: days_paid = 3,    benefit = 700 * 3/7 = 300
disabled 14 days: days_paid = 14,   benefit = 700 * 14/7 = 1400
```
